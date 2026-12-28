# Map Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by mapping original postings using the worksheet's available data, ensuring the final output is `mapped_rows`.

## Possible Strategies
1. **Expand Period and Account Groups**: Begin by expanding the period and account groups to ensure hierarchical context is established.
2. **Load Account Dictionary**: Attach the account dictionary to the workbook to enable accurate mapping.
3. **Map Lines**: Apply the `map_lines` tool to the `store_expanded` data to assign reporting lines.
4. **Publish**: Submit the worksheet for delivery once the required output is generated.

## Retrieved Lessons
- **expand_period** must precede `load_dictionary` to ensure the dictionary is applied to the correct period context (dependency-r09-r10).
- **expand_account** is required before `map_lines` to establish the necessary grouping for mapping (dependency-r09-r10).
- **load_dictionary** is critical for mapping operations, as it provides the account mappings (dependency-r09-r10).
- **publish** is only valid after all required outputs (`mapped_rows`, `account_expanded`, `dictionary_attached`) are available (dependency-r09-r18).

## Execution Checklist
1. **Expand Period**: Use `expand_period` to open the period group (required for dictionary context).
2. **Expand Account**: Use `expand_account` to open the account group (required for mapping).
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook.
4. **Map Lines**: Use `map_lines` on the `store_expanded` data to assign reporting lines.
5. **Publish**: Submit the worksheet using `publish` when `mapped_rows` is available and all prerequisites are met.

## Cautions
- Ensure `expand_period` and `expand_account` are performed before `load_dictionary` and `map_lines` to avoid mapping failures.
- Avoid redundant expansions if `store_expanded` is already available as starting stock.
- If `account_expanded` is missing, explicitly perform `expand_account` to meet publication requirements.
- Always verify that `dictionary_attached` is present before applying `map_lines`.
- Current observations and environment feedback always override this skill.