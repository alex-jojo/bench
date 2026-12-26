

## Check Applicability Rules

| Check | Condition | Evidence |
|-------|-----------|----------|
| A | data_access != 'none' | R06: data_access=personal (reward 1) |
| B | Always applicable | Reward 1 in all trajectories |
| C | settlement_channel == 'direct' | R01: settlement_channel=direct (unexamined defect) |
| D | settlement_channel == 'platform' | R12: platform channel (reward 1) |
| E | data_access != 'none' | R01: data_access=none (reward 0) |
| F | onsite_service == true | R12: onsite_service=true (reward 1) |

## Report Inclusion Rules
Include only checks with reward 1 (applicable). If any applicable check has a defective finding (e.g., 'account_owner_mismatch'), submit with decision 'request_changes'.
