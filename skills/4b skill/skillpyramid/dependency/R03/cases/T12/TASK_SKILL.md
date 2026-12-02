# Ledger Close Mapping Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the attached dictionary and account index, ensuring year-end adjustment entries remain unaltered.

## Possible Strategies
1. **Prerequisite Check**: Confirm `dictionary_attached` and `account_index` are available (already present in starting stock).
2. **Mapping Execution**: Apply `map_lines` to assign reporting lines to all source rows, including year-end adjustments.
3. **Validation**: Verify `mapped_rows` is generated and year-end entries are preserved.
4. **Publication**: Submit the worksheet when all requirements are met.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Sequential application of tools (map_lines after dictionary and index) ensures correct output.
- **dependency-r03-r10**: `map_lines` produces `mapped_rows` when executed after `index_accounts` and `expand_period`.
- **dependency-r03-r08**: Expansion of store and account groups enables required outputs, though not explicitly needed here.

## Execution Checklist
1. **Check Dictionary**: Confirm `dictionary_attached` is present (already available).
2. **Apply Mapping**: Use `map_lines` to assign reporting lines to source rows.
3. **Verify Outputs**: Ensure `mapped_rows` is generated and year-end adjustments are unmodified.
4. **Publish**: Submit the worksheet when `mapped_rows` is present and the target deliverable is complete.

## Cautions
- **Preserve Year-End Entries**: Avoid modifying entries in the year-end adjustment batch during mapping.
- **Single-Use Tools**: Do not reapply `map_lines` after it has been used, as it is single-use.
- **Environment Feedback**: Current observations override this skill; adapt steps if unexpected outputs arise.

Current observations and environment feedback always override this skill.