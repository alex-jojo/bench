# Reporting-Line Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the worksheet's base data and account expansion, ensuring the final output is `mapped_rows`.

## Possible Strategies
1. **Leverage existing account expansion**: Use `account_expanded` (already available in starting_stock) to contextualize source accounts.
2. **Apply `map_lines` directly**: Assign reporting lines to source accounts without requiring additional expansions (e.g., `expand_period` or `index_accounts`).
3. **Publish immediately**: Submit the worksheet after `map_lines` generates `mapped_rows`, as no further processing is needed.

## Retrieved Lessons
- **`map_lines` sufficiency**: The trajectory confirms that `map_lines` produces `mapped_rows` when applied after `account_expanded` (see dependency-r11-r05 and dependency-r11-r06).
- **Avoid redundant steps**: `index_accounts` and `load_dictionary` are unnecessary here, as `account_expanded` provides sufficient context (dependency-r11-r06).
- **Publish after validation**: Ensure `mapped_rows` is generated before publication (dependency-r11-r05).

## Execution Checklist
1. **Verify prerequisites**: Confirm `account_expanded` and `base_worksheet` are available (both are in starting_stock).
2. **Apply `map_lines`**: Use the `map_lines` tool to assign reporting lines to source accounts.
3. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated, ensuring no conflicting operations (e.g., `aggregate`) are applied.

## Cautions
- **Source rows availability**: If `source_rows` is missing, verify the `base_worksheet` contains the required data (as per common_instructions).
- **No irreversible operations**: Avoid applying tools like `aggregate` or `expand_*` unless explicitly required by the task.
- **Publish only when valid**: Ensure `mapped_rows` is present and no prior operations have voided the worksheet.

Current observations and environment feedback always override this skill.