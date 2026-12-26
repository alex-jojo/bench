# Year-End Adjustment Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Accounting mapping with prerequisites - deliver original postings with reporting lines assigned to each source account, preserving year-end adjustment batch entries.

## Possible Strategies
Verify dictionary_attachment and account_index prerequisites from starting_stock, then apply map_lines to original postings while preserving adjustment batch entries. Publish when mapped_rows is complete.

## Retrieved Lessons
- group-expansion-and-prerequisite-validation: Ensures dictionary_attached is present before mapping
- dependency-r08-r06: Workflow pattern of index-accounts->map-lines->publish
- dictionary-attachment-prerequisite: Confirms dictionary is attached before mapping operations

## Execution Checklist
1. **Inspect** worksheet to confirm `dictionary_attached` and `account_index` are present in starting_stock (already available per task instruction)
2. **Apply `map_lines`** to assign reporting lines to original postings (produces `mapped_rows`)
3. **Publish** worksheet when `mapped_rows` is available and matches deliverable specifications

## Cautions
- Avoid reusing already-applied operations (e.g., `load_dictionary` or `index_accounts` when outputs are in starting_stock)
- Ensure work_units ≥1 for mapping (3 available, 1 required)
- Preserve adjustment batch entries during mapping - verify no operations void existing entries
- Do not expand groups (account/period/store) unless required to unlock missing `source_rows` (not needed here)

Current observations and environment feedback always override this skill.