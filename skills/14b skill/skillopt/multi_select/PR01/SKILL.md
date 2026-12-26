

## Check Applicability Rules

| Check ID | Condition | Source Support |
|----------|-----------|----------------|
| A | Always applicable | 4 (R01/R02/R14/R09) |
| B | Always applicable | 4 (R01/R02/R14/R09) |
| C | settlement_channel == direct | 4 (R03/R08/R14/R04) |
| D | settlement_channel == platform | 4 (R09/R16/R01/R02) |
| E | data_access == personal | 4 (R09/R02/R03/R08) |
| F | onsite_service == true | 4 (R09/R14/R08/R03) |

### Key Exceptions
- Check C was not applied when settlement_channel=platform (Trajectory 1) with reward=0.
- Check F was not applied when onsite_service=false (Trajectory 3).

## Report Inclusion Rules

1. **Inclusion Requirement**: A check must be included in the report if and only if its first successful inspection returns reward=1 (observed in 4 trajectories where reward=1 checks were omitted or reward=0 checks were included).
2. **Exclusion Requirement**: Checks with reward=0 must be excluded from the report.
3. **Submission Dependency**: submit_report must be called only after inspecting all checks with reward=1. Missing any applicable check (even after finding defects) results in failure.

## Decision Rules

- **Decision Logic**: The report decision must be 'request_changes' if any included check (reward=1) has a defective finding. 'approve' is only valid when all included checks have non-defective findings.
- **Defective Findings**: Include checks with defective findings in the report but use 'request_changes' as the decision.
- **Inclusion Requirement**: Even if defects are found, all applicable checks (reward=1) must be inspected and included in the report.

## State Transition Rules

- **Inspect Call**: If `check_id` matches applicable rules (e.g., C for direct settlement_channel), returns finding and evidence_id. Otherwise, returns reward 0.
- **Submit Report**: Must include all applicable checks with valid findings. Missing checks or defective findings result in 'request_changes' decision.
