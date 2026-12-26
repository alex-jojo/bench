

## Check Applicability Rules

| Check ID | Condition | Source |
|----------|-----------|--------|
| A | Always applicable (entity identity check) | Success group (support=4) |
| B | Always applicable (account ownership check) | Success group (support=4) |
| C | `settlement_channel` == 'direct' | Both groups (support=4) |
| D | `settlement_channel` == 'platform' | Both groups (support=4) |
| E | `data_access` == 'personal' | Success group (support=4) |
| F | Always applicable (onsite staff credentials) | Success group (support=4) |

## Report Inclusion Rules

| Rule | Description | Evidence |
|------|-------------|---------|
| 1 | Include only checks with reward=1 (applicable) | Both groups (support=4) |
| 2 | Exclude checks with reward=0 (inapplicable) | Both groups (support=4) |
| 3 | Decision=approve if all applicable checks are consistent | Success group (support=4) |
| 4 | Decision=request_changes if any applicable check has defective finding | Success group (support=4) |

## State Transition Rules

| Check | Applicability Condition | Reward | Report Inclusion |
|-------|-------------------------|--------|------------------|
| C | `settlement_channel` == 'direct' | 1 | Required |
| D | `settlement_channel` == 'platform' | 1 | Required |
| E | `data_access` == 'personal' | 1 | Required |
| F | Always applicable | 1 | Required |
| A | Always applicable | 1 | Required |
| B | Always applicable | 1 | Required |
