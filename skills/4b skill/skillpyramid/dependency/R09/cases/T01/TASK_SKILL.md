# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the `index_accounts` tool and publish the completed worksheet.

## Possible Strategies
1. Apply the `index_accounts` tool to directly produce the required `account_index` output.
2. Verify that `account_index` is present in available_outputs after processing.
3. Publish the worksheet when the required output is materialized.

## Retrieved Lessons
- **index_accounts**: Directly produces the required `account_index` output, eliminating the need for intermediate steps like expanding groups or mapping lines.
- **tool-based-data-expansion-mapping**: Validates that `index_accounts` is the optimal tool for this task, as it directly matches the required output without requiring additional expansions or mappings.
- **dependency-r09-r01**: Confirms that `account_expanded` is not required here, as the task focuses on indexing source accounts rather than expanding groups.

## Execution Checklist
1. **Check available_outputs**: Ensure `base_worksheet` is present (already confirmed from initial observation).
2. **Apply `index_accounts`**: Execute the tool to generate `account_index` from the base worksheet.
3. **Verify `account_index`**: Confirm it is now in available_outputs after the tool is applied.
4. **Publish**: Submit the worksheet for delivery once `account_index` is present.

## Cautions
- **Single-use processing**: Applying `index_accounts` after it has been used elsewhere will void the candidate. Ensure it is applied only once.
- **Prerequisite check**: The `base_worksheet` must contain the necessary account data for `index_accounts` to function correctly.
- **No redundant steps**: Avoid using tools like `expand_account` or `load_dictionary` unless explicitly required by the task, as they are not necessary for this specific deliverable.

Current observations and environment feedback always override this skill.