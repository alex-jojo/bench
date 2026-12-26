# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to source accounts while preserving year-end adjustment entries.

## Possible Strategies
Leverage preloaded `account_index` and `dictionary_attached` from starting_stock to minimize calls. Expand account group if `source_rows` are missing, then apply `map_lines` to generate `mapped_rows`. Publish immediately upon completion.

## Retrieved Lessons
- **dependency-r09-r06**: Confirmed that `map_lines` requires `account_index` and `dictionary_attached` (both present in starting_stock). No need to re-run index or load steps.
- **group-expansion-data-processing-workflow**: Validates that `expand_account` is needed to unlock `source_rows` if they are not in starting_stock.
- **dependency-r09-r08**: Confirms `expand_account` generates `source_rows` required for `map_lines`.

## Execution Checklist
1. **Verify prerequisites**: Confirm `account_index` and `dictionary_attached` are in starting_stock (they are).
2. **Check for source_rows**: If missing (observed in initial observation), execute `expand_account` to generate them.
3. **Map lines**: Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.
4. **Publish**: Submit via `publish` when `mapped_rows` is available and year-end entries remain intact.

## Cautions
- **Do not alter year-end adjustment entries**: Ensure no operations void the batch's separate entries.
- **Monitor work units**: `map_lines` consumes 1 work unit; confirm 3 units are available.
- **Avoid redundant expansions**: Only expand account group if `source_rows` are missing.
- **Validate output**: Confirm `mapped_rows` meets deliverable requirements before publishing.

Current observations and environment feedback always override this skill.