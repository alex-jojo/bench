# Generate Mapped Rows from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for reporting-line detail using preloaded dictionary and index, preserving year-end adjustment entries with equal signed amounts.

## Possible Strategies
1. Confirm `dictionary_attached` is available (already in starting_stock)
2. Apply `map_lines` to assign reporting lines to source accounts
3. Verify `mapped_rows` meets preservation requirements for year-end adjustments

## Retrieved Lessons
- Use `map_lines` directly after confirming `dictionary_attached` (from dependency-r12-r17)
- Avoid unnecessary group expansions when base worksheet is preloaded (from dependency-r12-r05)
- Ensure `mapped_rows` is generated before publication (from dependency-r12-r06)

## Execution Checklist
- [ ] Inspect available_outputs to confirm `dictionary_attached` is present
- [ ] Call `map_lines` to assign reporting lines to source accounts
- [ ] Verify `mapped_rows` contains preserved separate entries with equal signed amounts
- [ ] Publish worksheet when `mapped_rows` is confirmed complete

## Cautions
- Do not expand account/period/store groups unnecessarily (already in starting_stock)
- Ensure `account_index` is available for mapping (already in starting_stock)
- Failure to confirm `dictionary_attached` before `map_lines` voids the candidate
- Preserve original postings' signed amounts during mapping

Current observations and environment feedback always override this skill.