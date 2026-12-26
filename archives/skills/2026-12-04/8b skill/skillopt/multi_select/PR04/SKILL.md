

## Mandatory Check Inclusion
Always include all checks with reward=1 in the report. If any check has reward=1, inspect it and add to report. Never submit without inspecting all applicable checks.

## Check Coverage Rule
Always inspect all checks that meet any of these conditions:
1. Check's attribute pair matches application attributes
2. Reward signal indicates applicability (reward=1)
3. Policy requires mandatory checks

Include all inspected checks in report, even if defects found.

## Decision Based on Findings
Use findings from inspections to determine the decision: submit `request_changes` if any defective findings exist, otherwise use `approve`.

## Proper Report Submission
Submit the report only after inspecting all applicable checks. Ensure all required checks are included exactly once in the report with their findings and evidence IDs.
