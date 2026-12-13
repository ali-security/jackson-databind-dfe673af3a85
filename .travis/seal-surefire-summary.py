#!/usr/bin/env python3
"""Print a per-test skip report and a total test summary from surefire XML reports.

Exits non-zero when any test failed or errored, or when no reports were found.
"""
import glob
import os
import sys
import xml.etree.ElementTree as ET

report_dir = sys.argv[1] if len(sys.argv) > 1 else "target/surefire-reports"
files = sorted(glob.glob(os.path.join(report_dir, "TEST-*.xml")))
if not files:
    print("No surefire reports found in %s" % report_dir)
    sys.exit(1)

total = failures = errors = skipped = 0
skip_lines = []
fail_lines = []
for path in files:
    root = ET.parse(path).getroot()
    for case in root.iter("testcase"):
        total += 1
        name = "%s.%s" % (case.get("classname"), case.get("name"))
        if case.find("skipped") is not None:
            skipped += 1
            reason = case.find("skipped").get("message") or "no message given (@Ignore)"
            skip_lines.append("SKIPPED: %s -- %s" % (name, reason))
        elif case.find("failure") is not None:
            failures += 1
            fail_lines.append("FAILED: %s" % name)
        elif case.find("error") is not None:
            errors += 1
            fail_lines.append("ERROR: %s" % name)

for line in fail_lines:
    print(line)
for line in skip_lines:
    print(line)
passed = total - failures - errors - skipped
print("Report files: %d" % len(files))
print(
    "TOTAL: Tests run: %d, Passed: %d, Failures: %d, Errors: %d, Skipped: %d"
    % (total, passed, failures, errors, skipped)
)
sys.exit(1 if failures or errors else 0)
