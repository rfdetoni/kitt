from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .catalog import CatalogError, EcosystemCatalog
from .core import InstallerError, InstallerOptions
from .path_priority import ensure_managed_path
from .platforms import PlatformAdapter
from .progress import InstallProgress
from .release_manifest import load_release_refs
from .source_free import SourceFreeEcosystemInstaller
from .ui import UserCancelled, choose_modules


_TRUTHY = {"1", "true", "yes", "on"}


def _source_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _split_modules(values: list[str] | None) -> list[str]:
    result: list[str] = []
    for value in values or []:
        for item in value.split(","):
            item = item.strip()
            if item and item not in result:
                result.append(item)
    return result


def _env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in _TRUTHY


@contextmanager
def _quiet_install_output() -> Iterator[Path]:
    """Redirect installer/build chatter to a temporary log while keeping the UI clean."""
    fd, raw_path = tempfile.mkstemp(prefix="kitt-install-", suffix=".log")
    os.close(fd)
    path = Path(raw_path)
    saved_stdout = os.dup(1)
    saved_stderr = os.dup(2)
    try:
        sys.stdout.flush()
        sys.stderr.flush()
        with path.open("ab", buffering=0) as sink:
            os.dup2(sink.fileno(), 1)
            os.dup2(sink.fileno(), 2)
            try:
                yield path
            finally:
                sys.stdout.flush()
                sys.stderr.flush()
    finally:
        os.dup2(saved_stdout, 1)
        os.dup2(saved_stderr, 2)
        os.close(saved_stdout)
        os.close(saved_stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kitt-installer",
        description=(
            "Install K.I.T.T. ecosystem modules. Selecting a module automatically "
            "pulls its required dependencies. Optional integrations are explicit."
        ),
    )
    parser.add_argument(
        "--modules",
        action="append",
        metavar="MODULES",
        help="comma-separated top-level modules (for example: agent-cli)",
    )
    parser.add_argument(
        "--preset",
        help="catalog preset (agent, agent-proxy-minimal, assistant, web, full)",
    )
    parser.add_argument(
        "--minimal",
        action="store_true",
        help="resolve only strict 'requires' dependencies; do not auto-install optional companions",
    )
    parser.add_argument(
        "--channel",
        choices=("edge", "release"),
        default=os.environ.get("KITT_CHANNEL") or "edge",
        help=(
            "component resolution channel: edge follows main; release uses "
            "ecosystem.release.json immutable SHAs (default: edge)"
        ),
    )
    parser.add_argument(
        "--ref",
        default=os.environ.get("KITT_REF") or "main",
        help=(
            "diagnostic branch/tag/SHA override for every selected repository; "
            "release channel requires the default main sentinel"
        ),
    )
    parser.add_argument("--root", type=Path, help="installation root")
    parser.add_argument("--bin-dir", type=Path, help="command launcher directory")
    parser.add_argument("--with-reverse-proxy", action="store_true", help="also install the optional Reverse Proxy (defaults to Agent + Proxy if no selection is given)")
    parser.add_argument("--with-autopilot-image", action="store_true", help="explicitly prefetch the Linux Docker sandbox image; no automatic image download")
    parser.add_argument("--with-ai-workers", action="store_true", help="also install heavy AI/STT worker dependencies")
    parser.add_argument("--with-browserless", action="store_true", help="install the optional Browserless research SDK with Agent CLI")
    rea = parser.add_mutually_exclusive_group()
    rea.add_argument("--with-rea", action="store_true", help="install REA 6.4.0 in user prefix (included in --preset full)")
    rea.add_argument("--skip-rea", action="store_true", help="skip optional REA CLI from full preset")
    parser.add_argument("--with-re-lab", action="store_true",
        help="after full install, provision a Docker Linux RE full toolbox and fresh Dockur Windows 11 VM")
    parser.add_argument("--re-runtime", choices=("docker",), default="docker")
    parser.add_argument("--re-profile", choices=("full",), default="full")
    parser.add_argument("--re-windows", choices=("dockurr",), default="dockurr")
    parser.add_argument("--re-windows-version", choices=("11",), default="11")
    parser.add_argument("--re-oracle-bootstrap", action="store_true",
        help="Prepare Windows OpenSSH and SHA-pinned Win32 probes via Dockur OEM")
    parser.add_argument("--re-oracle-recreate", action="store_true",
        help="Legacy option (rejected); use kitt re lab recreate with a scoped token")
    parser.add_argument("--accept-windows-license", action="store_true",
        help="Confirm Windows licensing and consent to Microsoft media downloads")
    parser.add_argument("--with-vm-lab", action="store_true", help="check Linux VM prerequisites; provision only with --vm-image-sha512")
    parser.add_argument("--vm-image-sha512", help="Trusted SHA512 pin of Debian cloud image for explicit provisioning")
    parser.add_argument("--vm-image-url", help="Official Debian cloud image URL override")
    parser.add_argument("--vm-gpg-keyring", type=Path, help="Trusted GPG keyring for SHA512SUMS.sign verification")
    parser.add_argument("--vm-gateway-port", type=int, default=3000, help="Host model gateway port (0 disables)")
    parser.add_argument("--with-vm-containers", action="store_true",
        help="check Docker/Podman QEMU support; include KITT Agent CLI")
    parser.add_argument("--vm-container-runtime", choices=["auto", "docker", "podman"], default="auto")
    parser.add_argument("--vm-container-image-profile", choices=["base", "wine", "full"], default="full")
    parser.add_argument("--vm-pull-images", action="store_true",
        help="explicitly fetch QEMU and RE toolbox prebuilt images after installation")
    parser.add_argument(
        "--no-auto-prerequisites",
        action="store_true",
        help="do not bootstrap supported missing prerequisites in non-interactive mode",
    )
    parser.add_argument(
        "--portable",
        action="store_true",
        help="skip Rust/native builds only for selections that do not require Toolbox",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="compatibility flag for legacy managed installs",
    )
    parser.add_argument(
        "--yes",
        "-y",
        action="store_true",
        help="non-interactive; use --modules/--preset or the default agent preset",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="show repository, build and package-manager output",
    )
    parser.add_argument("--dry-run", "--plan", action="store_true", help="resolve and validate the plan without changing the system")
    parser.add_argument("--no-start-services", action="store_true", help="install services without starting them")
    parser.add_argument("--update", action="store_true", help="update existing K.I.T.T. installation preserving N-1 rollback snapshot")
    parser.add_argument("--repair", action="store_true", help="clean interrupted staging and repair managed lockfile drift")
    parser.add_argument("--rollback", action="store_true", help="restore previous N-1 installation state and launchers")
    parser.add_argument("--capabilities", action="store_true", help="print honest host OS and hardware capabilities as JSON, then exit")
    parser.add_argument("--uninstall", action="store_true", help="remove the complete managed K.I.T.T. installation")
    parser.add_argument("--list", action="store_true", help="list modules and presets, then exit")
    parser.add_argument("--semantic-help", action="store_true", help="show explicit offline-capable local semantic model setup instructions without making changes")
    return parser


def _print_catalog(catalog: EcosystemCatalog) -> None:
    print(catalog.name)
    print("\nModules:")
    for module in sorted(catalog.modules.values(), key=lambda item: (item.order, item.id)):
        companions = [*module.requires, *module.companions]
        suffix = f" -> auto: {', '.join(companions)}" if companions else ""
        visibility = "" if module.selectable else " [internal dependency]"
        print(f"  {module.id:<14} {module.name:<22} {module.description}{visibility}{suffix}")
    print("\nPresets:")
    for preset_id in sorted(catalog.presets):
        print(
            f"  {preset_id:<14} {catalog.preset_names[preset_id]:<22} "
            f"{catalog.preset_descriptions[preset_id]}"
        )


def _ensure_launcher_priority(platform: PlatformAdapter, bin_dir: Path) -> None:
    """Fail installation finalization unless new terminals will prefer managed launchers."""
    path_ready = ensure_managed_path(platform, bin_dir)
    conflicts = platform.launcher_shadow_conflicts(bin_dir)
    if conflicts:
        details = ", ".join(f"{name} -> {active}" for name, active in sorted(conflicts.items()))
        raise InstallerError(
            "K.I.T.T. installed its launchers but could not guarantee that they are first in PATH: "
            f"{details}. Managed launcher directory: {bin_dir}"
        )
    if not path_ready:
        raise InstallerError(
            "K.I.T.T. installed its launchers but could not persist the managed launcher directory "
            f"at the front of PATH for new terminals: {bin_dir}"
        )


def _record_source_ref(
    root: Path,
    ref: str | None,
    channel: str = "edge",
    component_refs: dict[str, str] | None = None,
) -> None:
    """Persist the update channel used for the completed installation."""
    state_path = root / "installed-state.json"
    try:
        payload = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InstallerError(f"could not read installed state at {state_path}") from exc
    if not isinstance(payload, dict):
        raise InstallerError(f"installed state at {state_path} is not an object")

    source_ref = (ref or "main").strip() or "main"
    payload["source_ref"] = source_ref
    payload["source_channel"] = channel
    if component_refs:
        payload["component_refs"] = dict(sorted(component_refs.items()))
    else:
        payload.pop("component_refs", None)

    temporary = state_path.with_suffix(".ref.tmp")
    try:
        temporary.write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, state_path)
    except OSError as exc:
        temporary.unlink(missing_ok=True)
        raise InstallerError(f"could not persist install source ref at {state_path}") from exc


def prepare_autopilot_image() -> dict[str, str]:
    """Prepare a sandbox image using only trusted installer-side Docker commands.

    Never expose Docker's host socket or authentication to an agent process.
    """
    image = "ghcr.io/rfdetoni/kitt-agent-cli:latest"
    docker = shutil.which("docker")
    if not docker:
        return {"status": "unavailable", "reason": "Docker CLI not installed"}
    try:
        info = subprocess.run(
            [docker, "info", "--format", "{{.Server.Version}}"],
            capture_output=True, text=True, check=False, timeout=12,
        )
        if info.returncode != 0:
            return {"status": "unavailable", "reason": "Docker daemon not accessible"}
        inspect = [docker, "image", "inspect", image, "--format", "{{.Id}}"]
        cached = subprocess.run(
            inspect, capture_output=True, text=True, check=False, timeout=12,
        )
        if cached.returncode == 0:
            return {"status": "ready", "image": image, "source": "cache"}
        pulled = subprocess.run(
            [docker, "pull", image], capture_output=True, text=True,
            check=False, timeout=900,
        )
        if pulled.returncode != 0:
            return {"status": "failed", "reason": (pulled.stderr or "image pull failed")[-700:]}
        verified = subprocess.run(
            inspect, capture_output=True, text=True, check=False, timeout=12,
        )
        if verified.returncode != 0:
            return {"status": "failed", "reason": "image was not visible after pull"}
        return {"status": "ready", "image": image, "source": "pull"}
    except (OSError, subprocess.SubprocessError) as exc:
        return {"status": "failed", "reason": str(exc)[:700]}


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.semantic_help:
        print("Local multilingual semantics (opt-in):")
        print("  1. Install/start your own Ollama daemon bound to http://127.0.0.1:11434")
        print("  2. Explicitly run: ollama pull qllama/multilingual-e5-small:q8_0")
        print("  3. In KITT TUI run /semantic doctor, then /semantic test <request>")
        print("  4. Set KITT_SEMANTIC_MODE=auto and KITT_SEMANTIC_LOCAL_MODEL=qllama/multilingual-e5-small:q8_0")
        print("  5. Optional offline lexical data (no Ollama): build scripts/build_semantic_lexicon.py from the Agent checkout")
        print("  6. Export KITT_SEMANTIC_LEXICON_DB=/path/to/lexicon.db to use an operator-built index")
        print("  See https://github.com/rfdetoni/kitt-agent-cli/blob/main/docs/SEMANTIC_LEXICON.md for corpus licenses.")
        print("No model is downloaded, no service is started, and no provider is changed by this helper.")
        return 0
    source_root = _source_root()
    quiet_log: Path | None = None
    active_progress: InstallProgress | None = None
    verbose = bool(args.verbose or _env_flag("KITT_VERBOSE"))
    non_interactive = bool(args.yes or _env_flag("KITT_NON_INTERACTIVE"))

    try:
        catalog = EcosystemCatalog.load(source_root)
        channel = str(args.channel).strip().lower()
        if channel == "release" and (str(args.ref).strip() or "main") != "main":
            raise InstallerError(
                "--channel release cannot be combined with a non-main --ref override"
            )
        component_refs: dict[str, str] | None = None
        if channel == "release":
            component_refs = load_release_refs(source_root, catalog)

        platform = PlatformAdapter.detect()
        if args.capabilities:
            print(json.dumps(platform.host_capabilities(), indent=2, sort_keys=True))
            return 0
        if args.re_oracle_bootstrap and not args.with_re_lab:
            raise InstallerError("--re-oracle-bootstrap requires --with-re-lab")
        if args.re_oracle_recreate:
            raise InstallerError("Use token-gated kitt re lab recreate --dry-run/--confirm instead")
        if args.with_re_lab and not args.uninstall and not args.dry_run:
            if not args.yes or not args.accept_windows_license:
                raise InstallerError("RE lab requires --yes and --accept-windows-license")
        if args.with_re_lab and not args.uninstall:
            if (args.preset or os.environ.get("KITT_PRESET")) != "full":
                raise InstallerError("--with-re-lab requires --preset full")
            from .re_lab import check_re_lab
            check_re_lab(runtime=args.re_runtime, profile=args.re_profile,
                         windows=args.re_windows, version=args.re_windows_version)
        if args.vm_image_sha512 is not None:
            if not args.with_vm_lab or not re.fullmatch(r"[a-f0-9]{128}", args.vm_image_sha512):
                raise InstallerError("--vm-image-sha512 requires --with-vm-lab and a trusted 128-digit hex checksum")
            if not 0 <= args.vm_gateway_port <= 65535:
                raise InstallerError("Invalid VM gateway port")
        if args.with_vm_lab and not args.uninstall:
            from .vm_lab import check_vm_lab
            if args.vm_image_sha512:
                check_vm_lab(provision=True)
            else:
                check_vm_lab()
        if args.vm_pull_images and not args.with_vm_containers:
            raise InstallerError("--vm-pull-images requires --with-vm-containers")
        if args.with_vm_containers and not args.uninstall:
            from .vm_containers import check_container_runtime
            args.vm_container_runtime = check_container_runtime(args.vm_container_runtime)["runtime"]
        if args.list:
            _print_catalog(catalog)
            return 0

        root = (args.root or platform.default_root()).expanduser().resolve()
        bin_dir = (args.bin_dir or platform.default_bin_dir()).expanduser().resolve()
        options = InstallerOptions(
            root=root,
            bin_dir=bin_dir,
            force=bool(args.force),
            ref=args.ref,
            component_refs=component_refs,
            with_ai_workers=bool(args.with_ai_workers),
            with_browserless=bool(args.with_browserless),
            portable=bool(args.portable),
            dry_run=bool(args.dry_run),
            start_services=not bool(args.no_start_services),
            auto_prerequisites=bool(
                non_interactive
                and not args.no_auto_prerequisites
                and not _env_flag("KITT_NO_AUTO_PREREQUISITES")
            ),
        )
        installer = SourceFreeEcosystemInstaller(catalog, platform, options)
        if args.repair:
            report = installer.repair_interrupted_install()
            print(json.dumps(report, indent=2, sort_keys=True))
            return 0
        if args.rollback:
            report = installer.rollback_to_previous()
            print(json.dumps(report, indent=2, sort_keys=True))
            return 0
        if args.uninstall:
            from .rea_cli import remove_rea_launcher
            remove_rea_launcher(root, bin_dir)
            installer.uninstall()
            return 0

        requested = _split_modules(args.modules)
        env_modules = os.environ.get("KITT_MODULES")
        if not requested and env_modules:
            requested = _split_modules([env_modules])
        preset = args.preset or os.environ.get("KITT_PRESET")
        if preset:
            requested.extend(
                module for module in catalog.preset(preset) if module not in requested
            )
        with_rea = bool(args.with_rea or (preset == "full" and not args.skip_rea))
        if args.with_ai_workers and "ai-workers" not in requested:
            requested.append("ai-workers")
        if args.with_vm_lab and "agent-cli" not in requested:
            requested.append("agent-cli")
        if args.with_vm_containers and "agent-cli" not in requested:
            requested.append("agent-cli")

        if not requested:
            if non_interactive or args.with_reverse_proxy:
                requested = list(catalog.preset(catalog.default_preset))
            else:
                requested = list(choose_modules(catalog))

        if args.with_reverse_proxy and "reverse-proxy" not in requested:
            requested.append("reverse-proxy")
        minimal = bool(args.minimal or _env_flag("KITT_MINIMAL"))
        resolution = catalog.resolve(requested, include_companions=not minimal)
        if args.with_autopilot_image and ("agent-cli" not in resolution.ids or platform.name != "linux"):
            raise InstallerError("--with-autopilot-image requires Agent CLI on Linux")
        concise = not verbose and not args.dry_run
        if concise:
            active_progress = InstallProgress()
            active_progress.start()
            try:
                with _quiet_install_output() as log_path:
                    quiet_log = log_path
                    installer.install(resolution)
                    _record_source_ref(root, args.ref, channel, component_refs)
                _ensure_launcher_priority(platform, bin_dir)
            except Exception:
                active_progress.finish(False)
                active_progress = None
                raise
            active_progress.finish(True)
            active_progress = None
            quiet_log.unlink(missing_ok=True)
            quiet_log = None
            if "agent-cli" in resolution.ids:
                print("Run: kitt")
        else:
            installer.install(resolution)
            if not args.dry_run:
                _record_source_ref(root, args.ref, channel, component_refs)
                _ensure_launcher_priority(platform, bin_dir)
        optional_failed = False
        if args.with_autopilot_image and "agent-cli" in resolution.ids and platform.name == "linux" and not args.dry_run:
            status = prepare_autopilot_image()
            if status["status"] == "ready":
                print(f"KITT autonomous Docker sandbox: {status['image']} ready ({status['source']}).")
            elif status["status"] == "failed":
                print(
                    "KITT autonomous sandbox Docker image is unavailable: "
                    + status["reason"] + ". Bubblewrap can still be used.",
                    file=sys.stderr,
                )
                optional_failed = True
            else:
                print(
                    "KITT autonomous Docker fallback unavailable: " + status["reason"]
                    + ". Bubblewrap may be used when functional.",
                    file=sys.stderr,
                )
        if with_rea and not args.dry_run:
            from .rea_cli import ReaInstallError, install_rea
            try:
                report = install_rea(root, bin_dir)
                print(f"REA {report['version']} installed in KITT managed prefix. "
                      "Run 'kitt plugins enable kitt-rea' inside an authorized workspace to activate MCP.")
            except (ReaInstallError, OSError, subprocess.SubprocessError) as error:
                print(
                    f"K.I.T.T. installed; REA component incomplete: {error}. "
                    "Install Node 24 LTS and rerun with --with-rea.",
                    file=sys.stderr,
                )
                optional_failed = True
        if args.with_vm_containers and args.vm_pull_images and not args.dry_run:
            from .vm_containers import VMContainerError, pull_prebuilt
            try:
                pull_prebuilt(root, runtime=args.vm_container_runtime,
                              profile=args.vm_container_image_profile)
            except (VMContainerError, OSError, subprocess.SubprocessError) as error:
                print(
                    f"K.I.T.T. installation completed. Optional VM images were not downloaded: {error}. "
                    "Use 'kitt vm container build' or 'kitt vm container pull' later.",
                    file=sys.stderr,
                )
                optional_failed = True
        if args.with_re_lab and not args.dry_run:
            from .re_lab_delegate import provision_with_agent
            from .re_lab import ReLabError
            try:
                re_report = provision_with_agent(
                    root, runtime=args.re_runtime, profile=args.re_profile,
                    windows=args.re_windows, version=args.re_windows_version,
                    accept_license=args.accept_windows_license, yes=args.yes)
                print("K.I.T.T. RE lab: " + re_report["status"])
                print("  Windows console: http://127.0.0.1:8006")
                print("  Inspect: kitt re lab status --json")
                print("  Verify: kitt re lab verify --full")
                print("  Oracle ready: UNVERIFIED until authenticated guest verification")
            except (ReLabError, OSError, subprocess.SubprocessError) as error:
                print(f"K.I.T.T. installed; RE lab incomplete: {error}", file=sys.stderr)
                optional_failed = True
        if args.with_vm_lab and args.vm_image_sha512 and not args.dry_run:
            from .vm_lab import prepare_guest, VMLabPrerequisiteError
            try:
                profile = prepare_guest(
                    root,
                    image_sha512=args.vm_image_sha512,
                    gateway_port=args.vm_gateway_port,
                    image_url=args.vm_image_url,
                    gpg_keyring=args.vm_gpg_keyring,
                )
                print(f"Debian guest ready: {profile}")
            except (VMLabPrerequisiteError, OSError, subprocess.SubprocessError) as error:
                print(f"K.I.T.T. installed; Debian guest not provisioned: {error}", file=sys.stderr)
                optional_failed = True
        return 1 if optional_failed else 0
    except UserCancelled as exc:
        if active_progress is not None:
            active_progress.finish(False)
        print(str(exc), file=sys.stderr)
        return 130
    except (CatalogError, InstallerError, OSError, ValueError) as exc:
        if active_progress is not None:
            active_progress.finish(False)
        print(f"K.I.T.T. install failed: {exc}", file=sys.stderr)
        if quiet_log is not None and quiet_log.exists():
            print(f"Details: {quiet_log}", file=sys.stderr)
            print("Re-run with KITT_VERBOSE=1 for live output.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
