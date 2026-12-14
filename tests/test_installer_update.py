from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from installer.catalog import EcosystemCatalog
from installer.cli import _record_source_ref, build_parser
from installer.platforms import PlatformAdapter
from installer.core import InstallerError
from installer.source_free import validate_reverse_proxy_lock


ROOT = Path(__file__).resolve().parents[1]


class InstallerUpdateRegressionTests(unittest.TestCase):
    def test_reverse_proxy_install_rejects_mismatched_lock_versions(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            proxy = Path(temp)
            (proxy / "package.json").write_text('{"version":"5.3.6"}', encoding="utf-8")
            (proxy / "package-lock.json").write_text(
                '{"version":"5.3.5","packages":{"":{"version":"5.3.5"}}}',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(InstallerError, "version mismatch"):
                validate_reverse_proxy_lock(proxy)

            (proxy / "package-lock.json").write_text(
                '{"version":"5.3.6","packages":{"":{"version":"5.3.6"}}}',
                encoding="utf-8",
            )
            self.assertEqual(validate_reverse_proxy_lock(proxy), "5.3.6")

    def test_default_install_tracks_main(self) -> None:
        with patch.dict(os.environ, {"KITT_REF": ""}):
            args = build_parser().parse_args([])
        self.assertEqual(args.ref, "main")

    def test_environment_can_override_component_ref(self) -> None:
        with patch.dict(os.environ, {"KITT_REF": "feature/test"}):
            args = build_parser().parse_args([])
        self.assertEqual(args.ref, "feature/test")

    def test_component_ref_defaults_to_main_and_accepts_explicit_override(self) -> None:
        catalog = EcosystemCatalog.load(ROOT)
        module = catalog.modules["agent-cli"]
        self.assertEqual(catalog.resolve_ref(module, None), "main")
        self.assertEqual(catalog.resolve_ref(module, ""), "main")
        self.assertEqual(catalog.resolve_ref(module, "main"), "main")
        self.assertEqual(catalog.resolve_ref(module, "v1.2.3"), "v1.2.3")

    def test_source_ref_is_persisted_for_main_install(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "installed-state.json"
            state.write_text(
                json.dumps({"schema_version": 1, "repositories": {}}),
                encoding="utf-8",
            )

            _record_source_ref(root, "main")

            payload = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(payload["source_ref"], "main")

    def test_default_source_ref_is_persisted_as_main(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "installed-state.json"
            state.write_text(
                json.dumps({"schema_version": 1, "repositories": {}}),
                encoding="utf-8",
            )

            _record_source_ref(root, None)

            payload = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(payload["source_ref"], "main")

    @unittest.skipIf(os.name == "nt", "POSIX process discovery requires POSIX user semantics")
    def test_posix_service_stop_targets_only_kitt_runtime_entrypoints(self) -> None:
        adapter = PlatformAdapter("linux", posix=True)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            kitt = bin_dir / "kitt"
            kittctl = bin_dir / "kittctl"
            kitt.write_text("#!/bin/sh\n", encoding="utf-8")
            kittctl.write_text("#!/bin/sh\n", encoding="utf-8")

            def which(name: str):
                if name == "systemctl":
                    return "/usr/bin/systemctl"
                if name == "pgrep":
                    return "/usr/bin/pgrep"
                return None

            with (
                patch("installer.platforms.shutil.which", side_effect=which),
                patch("installer.platforms._run_capture", side_effect=[
                    (0, ""),
                    (0, ""),
                    (0, ""),
                    (1, ""),
                ]) as run,
            ):
                adapter.stop_kitt_services(root, bin_dir)

            commands = [tuple(call.args[0]) for call in run.call_args_list]
            self.assertIn((str(kittctl), "service", "stop"), commands)
            self.assertIn((str(kitt), "daemon", "stop"), commands)
            self.assertTrue(any(command[:3] == ("/usr/bin/systemctl", "--user", "stop") for command in commands))
            pgrep = commands[-1]
            self.assertEqual(pgrep[0], "/usr/bin/pgrep")
            self.assertIn("kitt-reverse-proxy", pgrep[-1])
            self.assertNotIn(" kitt ", pgrep[-1])

    def test_reinstall_replaces_existing_launcher(self) -> None:
        adapter = PlatformAdapter("linux", posix=True)
        with tempfile.TemporaryDirectory() as temp:
            bin_dir = Path(temp)
            path = adapter.write_launcher(bin_dir, "kitt", ["/old/python", "-m", "old.module"])
            old = path.read_text(encoding="utf-8")

            replaced = adapter.write_launcher(
                bin_dir,
                "kitt",
                ["/new/python", "-m", "kitt.interface.cli.main"],
            )

            self.assertEqual(replaced, path)
            current = path.read_text(encoding="utf-8")
            self.assertNotEqual(current, old)
            self.assertIn("/new/python", current)
            self.assertNotIn("/old/python", current)
            self.assertTrue(os.access(path, os.X_OK))

    @unittest.skipIf(os.name == "nt", "symlink replacement requires POSIX symlink semantics")
    def test_reinstall_replaces_symlink_instead_of_overwriting_its_target(self) -> None:
        adapter = PlatformAdapter("linux", posix=True)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            legacy_target = root / "legacy-kitt"
            legacy_target.write_text("legacy executable", encoding="utf-8")
            launcher = bin_dir / "kitt"
            launcher.symlink_to(legacy_target)

            adapter.write_launcher(bin_dir, "kitt", ["/new/python", "-m", "kitt.interface.cli.main"])

            self.assertFalse(launcher.is_symlink())
            self.assertEqual(legacy_target.read_text(encoding="utf-8"), "legacy executable")
            self.assertIn("/new/python", launcher.read_text(encoding="utf-8"))

    def test_shadowed_launcher_is_detected(self) -> None:
        adapter = PlatformAdapter("linux", posix=True)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old_bin = root / "old-bin"
            new_bin = root / "new-bin"
            old_bin.mkdir()
            new_bin.mkdir()

            old = old_bin / "kitt"
            old.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            old.chmod(0o755)
            new = adapter.write_launcher(new_bin, "kitt", ["/new/python", "-m", "kitt.interface.cli.main"])

            with (
                patch.dict(os.environ, {"PATH": os.pathsep.join([str(old_bin), str(new_bin)])}),
                patch("installer.platforms.shutil.which", side_effect=lambda name: str(old) if name == "kitt" else None),
            ):
                conflicts = adapter.launcher_shadow_conflicts(new_bin)
                self.assertEqual(Path(conflicts["kitt"]), old)
                self.assertFalse(adapter.ensure_user_path(new_bin))

            with (
                patch.dict(os.environ, {"PATH": os.pathsep.join([str(new_bin), str(old_bin)])}),
                patch("installer.platforms.shutil.which", side_effect=lambda name: str(new) if name == "kitt" else None),
            ):
                self.assertEqual(adapter.launcher_shadow_conflicts(new_bin), {})
                self.assertTrue(adapter.ensure_user_path(new_bin))


if __name__ == "__main__":
    unittest.main()
