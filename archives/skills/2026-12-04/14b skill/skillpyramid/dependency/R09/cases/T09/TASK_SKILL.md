# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-data-processing to deliver source_rows containing original postings with period, store, source account, and signed amount.

## Possible Strategies
1. Expand account groups first to generate source_rows (per dependency-r09-r08)
2. Verify source_rows contains all required fields before publishing
3. Avoid redundant expansions of store/period groups unless explicitly required

## Retrieved Lessons
- From dependency-r09-r08: Expanding account groups via `expand_account` is necessary to generate source_rows, as confirmed in trajectory R08 where this operation directly enabled publication.
- From dependency-r09-r15: Mapping operations require source_rows, which must be generated through account expansion first.
- From dependency-r09-r11: Account expansion must precede period/store expansion to avoid irreversible failures.

## Execution Checklist
1. Confirm source_rows is not already present in available_outputs
2. Execute `expand_account` to generate account_expanded (required prerequisite for source_rows)
3. Verify source_rows appears in available_outputs after expansion
4. Publish when source_rows meets deliverable requirements (contains period, store, source account, and signed amount for each posting)

## Cautions
- Do not attempt to expand store/period groups before account expansion (dependency-r09-r11)
- Avoid using map_lines or aggregate unless required by the deliverable (not needed here)
- Monitor work_units to ensure sufficient resources for expansion and publication
- If source_rows does not appear after expand_account, investigate missing prerequisites (e.g., account_index or dictionary_attached)

Current observations and environment feedback always override this skill.