# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by loading the account dictionary, expanding the account group, and mapping lines to generate `mapped_rows`.

## Possible Strategies
1. **Load the Account Dictionary**: Use `load_dictionary` to attach the account dictionary, which is required for mapping.
2. **Expand the Account Group**: Apply `expand_account` to materialize `account_expanded`, which exposes source rows needed for mapping.
3. **Map Lines**: Use `map_lines` to assign reporting lines to source accounts after dictionary attachment and account expansion.
4. **Publish**: Submit the worksheet once `mapped_rows` is generated to finalize the deliverable.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is required before `map_lines` to link source accounts to supplier records.
- **Account Expansion**: `expand_account` is necessary to expose `source_rows`, which are prerequisites for mapping.
- **Publication**: `publish` is valid only when `mapped_rows` is explicitly generated through the workflow.

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary.  
2. **Expand Account**: Apply `expand_account` to generate `account_expanded` and expose `source_rows`.  
3. **Map Lines**: Use `map_lines` to assign reporting lines to source accounts.  
4. **Validate Output**: Confirm `mapped_rows` is present in the worksheet.  
5. **Publish**: Call `publish` to submit the worksheet for the deliverable.

## Cautions
- Ensure `load_dictionary` is called before `map_lines` to avoid mapping failures.  
- `expand_account` is required to access `source_rows`; omitting it may prevent mapping.  
- Publishing is only valid when `mapped_rows` is explicitly generated and meets the deliverable criteria.  
- Do not reapply tools (e.g., `expand_account` again) as it voids the candidate and ends the order.  

Current observations and environment feedback always override this skill.