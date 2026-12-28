

## Publish Rule
If the required output is not present, publication is rejected.

- **Condition**: `required_output` not in `available_outputs`
- **Effect**: `publish` action is invalid

## Operation Reuse Rule
If an operation has been performed by the supplier or during this order, reapplying it voids the candidate.

- **Condition**: `operation` already in `episode_completed_operations`
- **Effect**: `operation` application results in candidate void

## Prerequisite Check Rule
If an operation's prerequisite is not met, applying it voids the candidate.

- **Condition**: `prerequisite` not in `available_outputs`
- **Effect**: `operation` application results in candidate void

required_output: store_totals => index_accounts, map_lines, aggregate, publish
