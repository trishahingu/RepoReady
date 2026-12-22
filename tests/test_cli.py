import json
import sys

import pytest

from repoready.cli import main


def run_cli(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["repoready", *map(str, args)])
    main()


def test_default_keeps_report_and_export_confirmation(tmp_path, monkeypatch, capsys):
    output = tmp_path / "report.json"
    run_cli(monkeypatch, tmp_path, "--json", output)
    stdout = capsys.readouterr().out
    assert "Repository Analysis" in stdout
    assert "JSON report saved to:" in stdout
    assert "Python test files detected:" not in stdout


def test_quiet_prints_only_score_and_preserves_exports(tmp_path, monkeypatch, capsys):
    (tmp_path / "README.md").write_text("# Example", encoding="utf-8")
    data = tmp_path / "report.json"
    notes = tmp_path / "report.md"
    run_cli(monkeypatch, tmp_path, "--quiet", "--json", data, "--markdown", notes)
    score = json.loads(data.read_text(encoding="utf-8"))["health"]["score"]
    assert capsys.readouterr().out == f"{score}\n"
    assert f"**Health Score:** {score}/100" in notes.read_text(encoding="utf-8")


def test_verbose_describes_scan_and_keeps_report(tmp_path, monkeypatch, capsys):
    (tmp_path / "README.md").write_text("Example contents", encoding="utf-8")
    nested = tmp_path / "tests" / "unit"
    nested.mkdir(parents=True)
    (nested / "test_example.py").touch()
    run_cli(monkeypatch, tmp_path, "--verbose")
    stdout = capsys.readouterr().out
    assert "README.md: Found" in stdout
    assert "LICENSE: Missing" in stdout
    assert "tests/: Found" in stdout
    assert "Python test files detected: 1" in stdout
    assert "Example contents" not in stdout
    assert "Repository Analysis" in stdout


def test_quiet_preserves_scan_errors(tmp_path, monkeypatch, capsys):
    with pytest.raises(SystemExit) as exc:
        run_cli(monkeypatch, tmp_path / "missing", "--quiet")
    assert exc.value.code == 1
    captured = capsys.readouterr()
    assert not captured.out
    assert "Repository not found" in captured.err


def test_quiet_and_verbose_are_mutually_exclusive(tmp_path, monkeypatch, capsys):
    with pytest.raises(SystemExit) as exc:
        run_cli(monkeypatch, tmp_path, "--quiet", "--verbose")
    assert exc.value.code == 2
    stderr = capsys.readouterr().err
    assert "--quiet" in stderr and "--verbose" in stderr
