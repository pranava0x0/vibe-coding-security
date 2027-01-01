"""tools/check_sift_titles.py on synthetic cache files."""
import struct
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

TOOL = Path(__file__).resolve().parent.parent / "tools" / "check_sift_titles.py"
ACCOUNT = "00000000-aaaa-bbbb-cccc-000000000000"


def entry(title, address="https://claude.ai/chat/x", status=b"200"):
    url = (f"https://s-cdn.anthropic.com/images/1.gif?ui={ACCOUNT}&t={quote(title)}"
           f"&u={quote(address, safe='')}&z=1").encode()
    key = b"1/0/" + url
    return (struct.pack("<QIII", 0xFCFB6D1BA7725C30, 5, len(key), 0) + b"\0" * 4 + key
            + b"GIF89a\x01\x00" + b"HTTP/1.1 " + status + b"\0date:Fri, 11 Sep 2026 20:46:34 GMT\0")


def run(folder, *args):
    return subprocess.run([sys.executable, str(TOOL), "--path", str(folder), *args],
                          capture_output=True, text=True)


def test_counts_titles_without_printing_them(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Lease dispute letter - Claude"))
    (tmp_path / "b_0").write_bytes(entry("Claude"))
    (tmp_path / "c_0").write_bytes(b"unrelated")
    r = run(tmp_path)
    assert r.returncode == 1
    assert "address: 2" in r.stdout and "1 (1 different)" in r.stdout
    assert "2026-09-11 to 2026-09-11" in r.stdout
    assert "Lease" not in r.stdout and ACCOUNT not in r.stdout


def test_show_titles_prints_title_but_no_account_id(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Lease dispute letter - Claude"))
    r = run(tmp_path, "--show-titles")
    assert "Lease dispute letter\n" in r.stdout and ACCOUNT not in r.stdout


def test_generic_titles_exit_zero(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Claude"))
    r = run(tmp_path)
    assert r.returncode == 0 and "Nothing specific" in r.stdout


def test_prompt_in_page_address(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Claude", "https://claude.ai/new?q=my%20secret%20plan"))
    r = run(tmp_path)
    assert r.returncode == 1 and "secret" not in r.stdout


def test_error_reply_is_not_counted_as_answered(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Lease - Claude", status=b"503"))
    assert "HTTP 200 reply:            0" in run(tmp_path).stdout


def test_block_file_cache_with_several_requests(tmp_path):
    body = b"\0".join(entry(t).split(b"1/0/")[1].split(b"GIF89a")[0] for t in ("One - Claude", "Two - Claude"))
    (tmp_path / "data_1").write_bytes(b"\0" * 64 + body + b"\0")
    assert "2 (2 different)" in run(tmp_path).stdout


def test_missing_folder(tmp_path):
    assert run(tmp_path / "none").returncode == 2


def test_preview_pane_caches_are_read(tmp_path):
    main, pane = tmp_path / "Cache/Cache_Data", tmp_path / "Partitions/p1/Cache/Cache_Data"
    for folder, title in ((main, "Claude"), (pane, "Lease - Claude")):
        folder.mkdir(parents=True)
        (folder / "a_0").write_bytes(entry(title))
    r = run(main)
    assert "address: 2" in r.stdout and "1 (1 different)" in r.stdout


def test_control_characters_in_titles_are_not_printed(tmp_path):
    (tmp_path / "a_0").write_bytes(entry("Plan%1B%5B2J%0Ax"))
    out = run(tmp_path, "--show-titles").stdout
    assert "\x1b" not in out and "Plan" in out
