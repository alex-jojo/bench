# Source Posting Mapping and Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount by expanding accounting groups, loading a dictionary, and publishing the worksheet.

## Possible Strategies
1. **Expand Groups**: Apply `expand_account` and `expand_period` to materialize grouping keys.
2. **Load Dictionary**: Use `load_dictionary` to link accounts to supplier records.
3. **Map Lines**: Apply `map_lines` to assign reporting lines and generate required fields.
4. **Publish**: Submit the worksheet when it contains `source_rows` with the required details.

## Retrieved Lessons
- **Group Expansion Sequence**: Expand `account` and `period` groups before mapping (dependency-r04-r08).
- **Dictionary Loading**: Ensure `load_dictionary` is used to enable mapping (dependency-r04-r07).
- **Mapping Workflow**: `map_lines` produces `mapped_rows`, which are the required output (`source_rows`) in this task (dependency-r04-r10).

## Execution Checklist
1. **Check Group Expansions**: Confirm `account_expanded` and `period_expanded` are available (required for mapping).
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (prerequisite for mapping).
3. **Map Lines**: Apply `map_lines` to generate `mapped_rows` (required output).
4. **Publish**: Use `publish` when the worksheet contains `source_rows` with period, store, source account, and signed amount.

## Cautions
- Avoid reapplying tools already performed by the supplier or previous steps.
- Ensure `load_dictionary` is used before `map_lines` to avoid candidate voids.
- Verify that `source_rows` contains all required fields before publication.
- If `store_expanded` is already available, no additional expansion is needed.

Current observations and environment feedback always override this skill.