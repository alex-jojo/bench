# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to produce `mapped_rows` by assigning reporting lines to original postings, leveraging available tools and prerequisites.

## Possible Strategies
1. **Prerequisite Validation**: Ensure `source_rows` are available via expansion or starting_stock.
2. **Index and Dictionary Setup**: Use `index_accounts` and `load_dictionary` to prepare mapping prerequisites.
3. **Direct Mapping**: Apply `map_lines` to assign reporting lines once prerequisites are met.
4. **Optimized Publication**: Confirm deliverable meets requirements before finalizing with `publish`.

## Retrieved Lessons
- **dependency-r08-r06**: Confirmed that `index_accounts → load_dictionary → map_lines → publish` is optimal for `mapped_rows` deliverables when prerequisites are present.
- **data-preparation-workflow**: Emphasizes prerequisite validation and structured sequencing to avoid redundant operations.
- **dependency-r08-r08**: Highlights that group expansions (`expand_account`, `expand_store`) may be necessary to unlock `source_rows` if not already available in `starting_stock`.

## Execution Checklist
1. **Check for Source Rows**: If `source_rows` are missing from `available_outputs`, execute `expand_store` to unlock them (confirmed via trajectory R08 and R05).
2. **Index Accounts**: Run `index_accounts` to generate `account_index` if not present in `starting_stock`.
3. **Attach Dictionary**: Execute `load_dictionary` to ensure `dictionary_attached` is available for mapping.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
5. **Publish**: Verify `mapped_rows` is in `available_outputs` before calling `publish` to finalize the worksheet.

## Cautions
- Avoid redundant expansions (e.g., `expand_period` is already in `starting_stock` and not required here).
- Ensure `work_units` are sufficient before executing `map_lines` (costs 1 work unit).
- Do not call `aggregate` or other unrelated tools, as they are unnecessary for this deliverable.
- If `source_rows` remain unavailable after `expand_store`, consider `expand_account` as an alternative.

Current observations and environment feedback always override this skill.