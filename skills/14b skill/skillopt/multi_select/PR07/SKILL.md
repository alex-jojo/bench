

## Check Applicability Rules

| Check | Condition | Evidence |
|-------|-----------|---------|
| A | Always applicable | Observed in all trajectories with reward 1 (support_count=4) |
| B | Always applicable | Observed in all trajectories with reward 1 (support_count=4) |
| C | settlement_channel == "direct" | R15: reward 1 (direct), R08: reward 0 (platform) (support_count=4) |
| D | settlement_channel == "platform" | R08: reward 1 (platform), R15: reward 0 (direct) (support_count=4) |
| E | data_access != "none" | R15: reward 1 (anonymous), R04: reward 0 (none) (support_count=4) |
| F | onsite_service == true | R15: reward 1 (true), R08: reward 0 (false) (support_count=4) |

## Submission Requirements

1. Include all applicable checks exactly once in report
2. Use 'request_changes' if any applicable check has defective finding
3. Must inspect all applicable checks before submission
4. Uninspected checks must be excluded from report

## Decision Logic

- Decision = 'approve' only if all applicable checks have 'consistent' findings
- 'request_changes' required if any applicable check has defective finding (even if other checks are consistent)

## Observation Analysis

- Reward 1 = check is applicable
- Reward 0 = check is inapplicable
- Uninspected checks have no label but must be excluded from report
