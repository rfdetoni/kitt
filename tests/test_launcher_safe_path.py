from pathlib import Path
from types import SimpleNamespace

from installer.source_free import SourceFreeEcosystemInstaller


def test_agent_launcher_ignores_working_directory(tmp_path):
    installer = SourceFreeEcosystemInstaller.__new__(SourceFreeEcosystemInstaller)
    python = tmp_path / 'python'
    python.touch()
    installer._venv_python = lambda _: python
    calls = []
    installer._write_runtime_launcher = lambda name, argv: calls.append(argv) or Path(name)
    installer._install_launchers(SimpleNamespace(ids=['agent-cli']), tmp_path)
    assert calls == [[str(python), '-P', '-m', 'kitt.interface.cli.main']]
