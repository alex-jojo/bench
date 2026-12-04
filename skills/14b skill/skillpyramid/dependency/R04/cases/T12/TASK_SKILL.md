# Year-End Adjustment Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings while preserving year-end adjustment entries, using preloaded account index and dictionary.

## Possible Strategies
Leverage existing `account_index` and `dictionary_attached` from starting_stock to directly apply `map_lines`, avoiding redundant group expansions. Confirm deliverable completeness before publication.

## Retrieved Lessons
- From *expand-group-for-output-materialization*: Direct output generation patterns avoid unnecessary expansion when deliverable requirements are met.
- From *dependency-r04-r20*: Group expansion workflows are unnecessary when required outputs are already available in starting_stock.
- From *dependency-r04-r06*: Mapping requires `account_index` and `dictionary_attached` as prerequisites, both of which are present in starting_stock.

## Execution Checklist
1. Confirm `account_index` and `dictionary_attached` are present in starting_stock (they are).
2. Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
3. Verify `mapped_rows` appears in available_outputs.
4. Use `publish` to submit the worksheet when deliverable requirements are satisfied.

## Cautions
- Avoid applying `expand_account` or `expand_period` as they are not required for this deliverable.
- Ensure no conflicting expansions are applied if `mapped_rows` depends on group-expanded data (not the case here).
- Verify `dictionary_attached` is functionally valid before mapping; if invalid, load_dictionary may need reapplication.

Current observations and environment feedback always override this skill.