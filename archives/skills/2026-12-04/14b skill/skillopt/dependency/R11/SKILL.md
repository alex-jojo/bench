

## Operation Sequencing Rules
Follow this order: 1) expansions (expand_account/period/store) → 2) index_accounts/load_dictionary → 3) map_lines → 4) aggregate. Never perform aggregation without first completing mapping.

## Prerequisite Verification
Always inspect available_outputs and episode_completed_operations before executing any processing step. Confirm all prerequisites (e.g., dictionary_attached, account_index) are present and not already voided.

## Output Availability Check
Before performing any operation, verify if the required_output is already present in starting_stock. If so, skip unnecessary processing and proceed directly to publication.

## Confirm Output Completion Before Publishing
Only publish when the required output is explicitly present in available_outputs. Verify this through inspection before final submission.
