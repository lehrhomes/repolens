from __future__ import annotations

import json

from repolens.cli.main import main


def test_scan_json_and_incremental_cache(make_tree, tmp_path_factory, monkeypatch, capsys):
    monkeypatch.setenv("REPOLENS_DATA_DIR", str(tmp_path_factory.mktemp("data")))
    root = make_tree({"a.py": "import os\n", "web/app.ts": "export const x = 1\n"})

    assert main(["scan", str(root), "--json"]) == 0
    first = json.loads(capsys.readouterr().out)
    assert first["languages"] == {"python": 1, "typescript": 1}
    assert first["changes"]["added"] == ["a.py", "web/app.ts"]

    (root / "a.py").write_text("import sys\n", encoding="utf-8")
    assert main(["scan", str(root), "--json"]) == 0
    second = json.loads(capsys.readouterr().out)
    assert second["changes"]["modified"] == ["a.py"]
    assert second["changes"]["unchanged"] == 1


def test_scan_missing_folder_returns_error(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "nope"), "--no-cache"]) == 2
    assert "Not a folder" in capsys.readouterr().err
