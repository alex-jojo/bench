# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to original postings.

## Possible Strategies
Unlock source data via period expansion, index accounts for reference, apply line mapping, and finalize with publication. Prioritize prerequisites: dictionary attachment, account indexing, and source_rows availability.

## Retrieved Lessons
- **dependency-r11-r06**: Confirmed that `load_dictionary` and `index_accounts` are prerequisites for `map_lines` when account references are needed.
- **dependency-r11-r10**: Validated that `expand_period` is critical for generating `source_rows`, a prerequisite for `map_lines`.
- **dependency-r11-r20**: Highlighted that unnecessary operations like `map_lines` or `aggregate` should be avoided if the deliverable is `mapped_rows` alone.

## Execution Checklist
1. **Verify dictionary attachment**: If `dictionary_attached` is missing, use `load_dictionary` to attach the account dictionary.
2. **Index accounts**: Execute `index_accounts` to create `account_index` if it is not already present.
3. **Expand period group**: Use `expand_period` to unlock `source_rows` (required for `map_lines`) if missing.
4. **Map lines**: Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
5. **Publish**: Confirm `mapped_rows` is in `available_outputs`, then use `publish` to complete the task.

## Cautions
- Avoid reusing operations already performed by the supplier (e.g., `expand_store` or `aggregate` if not required).
- Ensure `work_units` are sufficient (6 available) for processing steps.
- Do not call `map_lines` without `source_rows` or `account_index` as prerequisites.
- Do not publish until `mapped_rows` is explicitly available in `available_outputs`.

Current observations and environment feedback always override this skill.