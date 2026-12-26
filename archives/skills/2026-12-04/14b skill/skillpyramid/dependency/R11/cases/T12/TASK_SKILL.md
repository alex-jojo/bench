# Map Source Postings with Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings using pre-existing `account_index` and `base_worksheet`, while preserving year-end adjustment entries.

## Possible Strategies
Leverage existing `account_index` from starting_stock, expand period to access `source_rows`, then apply `map_lines` to generate required output.

## Retrieved Lessons
- **index-accounts-for-batch-index**: Confirms `account_index` can be reused when already present in starting_stock
- **dependency-r11-r05**: Validates sequence of expanding period → mapping lines → publication when source_rows are missing
- **dependency-r11-r10**: Emphasizes prerequisite of account index availability before mapping operations

## Execution Checklist
1. Confirm `account_index` is available in starting_stock (already present)
2. Apply `expand_period` to unlock access to `source_rows` (required prerequisite for mapping)
3. Execute `map_lines` to assign reporting lines to original postings (generates `mapped_rows`)
4. Verify `mapped_rows` appears in available_outputs
5. Apply `publish` when deliverable requirements are satisfied

## Cautions
- Do not re-execute `index_accounts` as `account_index` is already in starting_stock
- Avoid expanding account/store groups that are not required (only period expansion needed)
- Ensure sufficient work_units (requires 2 units: 1 for expand_period, 1 for map_lines)
- Verify year-end adjustment entries remain intact after mapping

Current observations and environment feedback always override this skill.