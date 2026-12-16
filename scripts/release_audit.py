#!/usr/bin/env python3
"""Audit the manual against a new BrailleBlaster User Guide in one command.

Usage: python3 scripts/release_audit.py /path/to/brailleblaster-docs/source

It (1) compares the guide's headings with data/guide-headings.json and lists what was added or
removed, (2) runs verification/audit_against_guide.py (menu paths, shortcuts, margins), (3) runs every
quality gate in scripts/, and prints the next steps. It changes no files and exits 1 if a gate fails.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) < 2:
    print(__doc__); sys.exit(2)
guide = Path(sys.argv[1])
fails = 0

print("== 1. Headings in the guide compared with the last audit")
snap = json.loads((ROOT / "data" / "guide-headings.json").read_text(encoding="utf-8"))
now = [re.sub(r"\s+", " ", h).strip() for h in re.findall(r"^#{2,6} (.+)$", (guide / "index.md").read_text(encoding="utf-8"), re.M)]
added = [h for h in now if h not in snap["headings"]]
removed = [h for h in snap["headings"] if h not in now]
print(f"   last audit: guide {snap['guide_version']}, commit {snap['guide_commit'][:10]} ({snap['guide_commit_date']})")
print(f"   now: {len(now)} headings | added {len(added)} | removed {len(removed)}")
for h in added: print("   + new section, check whether the manual covers it:", h)
for h in removed: print("   - removed or renamed, check the manual for stale steps:", h)

print("\n== 2. Menu paths, shortcuts and margins against the guide")
r = subprocess.run([sys.executable, str(ROOT / "verification" / "audit_against_guide.py"), str(guide)], capture_output=True, text=True)
print("\n".join("   " + l for l in r.stdout.splitlines()))
fails += r.returncode != 0

print("\n== 3. Quality gates")
for name, cmd in [("structure and rules", ["scripts/check_companion_manual.py"]), ("task format", ["scripts/lint_tasks.py"]),
                  ("task index", ["scripts/build_task_index.py", "--check"]), ("quick-reference cards", ["scripts/build_cards.py", "--check"]),
                  ("page status", ["scripts/build_status.py", "--check"]), ("feedback lines", ["scripts/add_feedback_links.py", "--check"])]:
    p = subprocess.run([sys.executable, str(ROOT / cmd[0])] + cmd[1:], capture_output=True, text=True)
    last = (p.stdout.strip().splitlines() or [""])[-1]
    print(f"   {'ok  ' if p.returncode == 0 else 'FAIL'} {name}: {last}")
    fails += p.returncode != 0

print("""
== Next steps
   1. For every added or removed heading above, update the matching task, then run the manual_improvement_prompt.json
      passes that apply (usually verify_against_application and coverage_gaps) with the new guide as the source.
   2. Run python3 verification/refresh_canonical.py <guide source> and review the diff of data/shortcuts.json and data/menus.json.
   3. Refresh data/guide-headings.json from the new guide, and update data/status.json (checked_on, live_test, unverified).
   4. Run verification/test-plan.md on the new version with NVDA, and record the results.
   5. Add a CHANGELOG entry and bump version.json as CONTRIBUTING.md describes.""")
sys.exit(1 if fails else 0)
