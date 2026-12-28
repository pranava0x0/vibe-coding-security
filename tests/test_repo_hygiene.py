"""Hygiene check for tracked files.

The repository is public and largely machine-written. This test keeps tracked
files self-contained: no tool session references, machine paths, contact
details or tool state. Advisory text quotes third parties, so two checks skip
the advisory corpus. The rule is in CLAUDE.md.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SELF = "tests/test_repo_hygiene.py"

# Third-party text lives here. Emails and paths in it come from the sources.
QUOTED_CORPUS = ("advisories/", "ALERTS.md", "llms.txt", "playbooks/", "prevention/",
                 "sources/cve-evidence/", ".claude/skills/vibe-security-update/advisory-index.jsonl")

SESSION_PATTERNS = {
    "agent session link": re.compile(r"claude\.ai/code/session|chatgpt\.com/codex/tasks/|cursor\.com/agents\?id="),
    "agent session id": re.compile(r"\bsession_0[0-9A-Za-z]{12,}\b"),
    "scheduled trigger id": re.compile(r"\btrig_0[0-9A-Za-z]{12,}\b"),
    "agent scratch or transcript path": re.compile(r"/tmp/claude-\d+/|\.claude/projects/-|/root/\.claude/"),
}
PATH_PATTERNS = {
    "macOS home path": re.compile(r"/Users/(?!<|you\b|me\b|USER\b|username\b|user\b|example\b|\$|\*|\{)[A-Za-z][A-Za-z0-9._-]*/"),
    "Windows home path": re.compile(r"C:\\Users\\(?!<|you\b|USER\b|username\b|user\b|\$|%|\*)[A-Za-z][A-Za-z0-9._-]*\\"),
    "Linux home path": re.compile(r"/home/(?!<|you\b|user\b|runner\b|USER\b|username\b|node\b|ubuntu\b|\$|\*|\{)[a-z][a-z0-9._-]*/"),
}
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[a-z]{2,}\b")
EMAIL_OK = re.compile(
    r"@users\.noreply\.github\.com$|^noreply@|@example\.(com|org|net)$|^git@github\.com$|^[^@]+@v?\d"
    # Role mailboxes of CNAs and vendors, which the skill notes cite as record assigners.
    r"|^(psirt|security|secure|support|cve|cret|cert|abuse|info|admin|help|contact|press)@",
)
PROJECT_NOTES = re.compile(
    r"\b(owner|maintainer)'?s? (other|own|personal|side|private)\b[^.\n]{0,40}\b(project|repo|repository|app|product|work)s?\b"
    r"|\b(owner|maintainer)'?s? [a-z-]+ (project|repo)s?\b"
    r"|\b(my|his|her|their) (other|personal|side) (project|repo|repository|app)s?\b",
    re.I,
)


def tracked_text_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    for name in out.splitlines():
        if name == SELF or name.startswith("dist/"):
            continue
        path = ROOT / name
        try:
            yield name, path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            continue


def _hits(patterns, skip_quoted):
    found = []
    for name, text in tracked_text_files():
        if skip_quoted and name.startswith(QUOTED_CORPUS):
            continue
        for label, pattern in patterns.items():
            for m in pattern.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                found.append(f"{name}:{line}: {label}")
    return found


def test_no_tool_session_references():
    found = _hits(SESSION_PATTERNS, skip_quoted=False)
    assert not found, "Remove these before committing:\n" + "\n".join(found[:40])


def test_no_machine_paths():
    found = _hits(PATH_PATTERNS, skip_quoted=True)
    assert not found, "Use a placeholder such as <repo>:\n" + "\n".join(found[:40])


def test_no_contact_addresses():
    found = []
    for name, text in tracked_text_files():
        if name.startswith(QUOTED_CORPUS):
            continue
        for m in EMAIL.finditer(text):
            if EMAIL_OK.search(m.group(0)):
                continue
            line = text.count("\n", 0, m.start()) + 1
            found.append(f"{name}:{line}: email address")
    assert not found, "An address outside quoted advisory text:\n" + "\n".join(found[:40])


def test_citation_author_format():
    text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert "given-names" not in text and "family-names" not in text, (
        "CITATION.cff uses a single `name` field."
    )


def test_no_tool_state_tracked():
    out = subprocess.run(["git", "ls-files", ".sessions", "*.local.md", "NOTES.md", ".claude/settings.local.json"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    assert not out, "Untrack these:\n" + out


def test_notes_are_self_contained():
    found = []
    for name, text in tracked_text_files():
        if name.startswith(("advisories/", "ALERTS.md", "llms.txt")) or name == "CLAUDE.md":
            continue
        if name.endswith("SKILL.md"):
            continue
        for m in PROJECT_NOTES.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            found.append(f"{name}:{line}")
    assert not found, "State the reason in terms of this repository:\n" + "\n".join(found[:40])
