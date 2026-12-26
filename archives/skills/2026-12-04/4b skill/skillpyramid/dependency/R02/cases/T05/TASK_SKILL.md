# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to each source account and deliver the processed `mapped_rows` output for publication.

## Possible Strategies
1. **Load the account dictionary** to enable mapping logic.
2. **Index accounts** to link source accounts to supplier records.
3. **Expand the account group** to materialize account-level data.
4. **Map lines** to assign reporting lines to postings.
5. **Publish** the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Use group expansions (`expand_account`) and mapping tools (`map_lines`) in sequence to generate required outputs.
- **dependency-r02-r06**: `load_dictionary` is required before `map_lines`, and `index_accounts` ensures accurate account linkage.
- **dependency-r02-r18**: `account_expanded` is critical for publication, so it must be explicitly generated.

## Execution Checklist
1. **Check if `dictionary_attached` is available**. If not, call `load_dictionary` to attach the account dictionary.
2. **Verify `account_expanded` is present**. If missing, call `expand_account` to materialize the account group.
3. **Run `index_accounts`** to build the batch index linking source accounts to supplier records.
4. **Execute `map_lines`** to assign reporting lines to original postings, producing `mapped_rows`.
5. **Confirm `mapped_rows` is available**. If so, call `publish` to submit the worksheet.

## Cautions
- Do not reapply tools already performed (e.g., `expand_account` or `index_accounts`).
- Ensure `dictionary_attached` is loaded before `map_lines`.
- Verify `account_expanded` is complete before mapping.
- If `mapped_rows` is missing, recheck prerequisites (e.g., `account_index` or `dictionary_attached`).
- Use `inspect` to confirm outputs and remaining resources before finalizing.

Current observations and environment feedback always override this skill.