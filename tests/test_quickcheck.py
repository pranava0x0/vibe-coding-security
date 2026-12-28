"""QUICKCHECK.md links resolve and tools/quickcheck.py finds a known advisory."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_quickcheck_links_exist():
    text = (ROOT / "QUICKCHECK.md").read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#]+)\)", text):
        if target.startswith("http"):
            continue
        assert (ROOT / target).exists(), f"QUICKCHECK.md links a missing file: {target}"


def test_quickcheck_tool_finds_a_cve_and_ignores_unknown_names():
    run = lambda *a: subprocess.run([sys.executable, str(ROOT / "tools" / "quickcheck.py"), *a],
                                    capture_output=True, text=True)
    hit = run("CVE-2026-160396")
    assert "advisories/2026-12-crush-" in hit.stdout
    miss = run("no-such-package-zzzz")
    assert miss.returncode == 0 and "No open advisory" in miss.stdout
