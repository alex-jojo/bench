# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping workflow to produce `mapped_rows` by assigning reporting lines to source accounts, ensuring prerequisites like `dictionary_attached` and `source_rows` are available.

## Possible Strategies
1. Attach the account dictionary via `load_dictionary` if missing.
2. Expand account, period, and store groups to unlock `source_rows`.
3. Apply `map_lines` to assign reporting lines to `source_rows`.
4. Publish once `mapped_rows` is available.

## Retrieved Lessons
- **group-expansion-and-prerequisite-validation**: Dictionary attachment (`load_dictionary`) must be completed before group expansions to ensure compatibility with subsequent operations like `map_lines`.
- **dependency-r08-r17**: `map_lines` is critical for producing `mapped_rows`, and it requires `source_rows` and `dictionary_attached` to be present.
- **dependency-r08-r08**: Group expansions (`expand_account`, `expand_period`, `expand_store`) are needed to unlock `source_rows` if they are missing from the worksheet.

## Execution Checklist
1. **Inspect** the worksheet to confirm `dictionary_attached` is present. If missing, apply `load_dictionary` to attach the account dictionary.
2. **Expand** the account, period, and store groups using `expand_account`, `expand_period`, and `expand_store` to unlock `source_rows` if they are not already available in `available_outputs`.
3. **Apply `map_lines`** to assign a reporting line to each original posting, producing `mapped_rows`.
4. **Publish** the worksheet once `mapped_rows` is available in `available_outputs`, ensuring no unnecessary operations like `aggregate` are used.

## Cautions
- Avoid redundant group expansions if `source_rows` are already available.
- Ensure `dictionary_attached` is present before applying `map_lines` to prevent voiding the candidate.
- Monitor `work_units` to avoid exhausting them before completing the workflow.
- Do not use `aggregate` as it produces unrelated `store_totals` and voids the candidate.

Current observations and environment feedback always override this skill.