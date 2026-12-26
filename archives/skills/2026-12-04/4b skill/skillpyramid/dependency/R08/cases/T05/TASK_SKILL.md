# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts through sequential tool application, ensuring prerequisite outputs are materialized and validated.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to enable mapping of source accounts to supplier records.
2. **Expand Account Group**: Open the account group to generate `account_expanded` for contextual mapping.
3. **Expand Store Group**: Open the store group to expose `source_rows` required for line assignment.
4. **Map Lines**: Assign reporting lines to original postings using the dictionary and expanded context.
5. **Publish**: Submit the worksheet once all prerequisites are met and deliverable criteria are validated.

## Retrieved Lessons
- **load_dictionary** is critical for linking source accounts to supplier records (dependency-r08-r05).
- **expand_account** and **expand_store** must precede `map_lines` to generate required contextual outputs (dependency-r08-r10).
- **map_lines** requires `dictionary_attached` and `source_rows` (dependency-r08-r05).
- **publish** is valid only after `mapped_rows` is explicitly generated (dependency-r08-r10).

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary (`dictionary_attached`).  
2. **Expand Account**: Apply `expand_account` to generate `account_expanded`.  
3. **Expand Store**: Use `expand_store` to expose `source_rows` and produce `store_expanded`.  
4. **Map Lines**: Execute `map_lines` to assign reporting lines, producing `mapped_rows`.  
5. **Validate Output**: Confirm `mapped_rows` is present in the worksheet.  
6. **Publish**: Call `publish` to submit the worksheet for delivery.

## Cautions
- Avoid reapplying tools already performed (e.g., `expand_account` or `load_dictionary`).
- Ensure `dictionary_attached` and `source_rows` are available before `map_lines`.
- Do not skip `expand_account` or `expand_store` if `account_expanded` or `store_expanded` are missing.
- Publication is only valid when `mapped_rows` is explicitly generated and all prerequisites are met.
- If `source_rows` are unavailable, recheck the worksheet for pre-existing data (e.g., from `base_worksheet`).