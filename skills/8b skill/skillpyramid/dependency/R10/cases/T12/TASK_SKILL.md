# Map Source Accounts to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines using existing account index and dictionary, ensuring year-end adjustment entries remain separate.

## Possible Strategies
1. Confirm account group expansion status
2. Validate dictionary attachment completeness
3. Execute mapping of original postings to reporting lines
4. Verify mapped_rows meets deliverable requirements

## Retrieved Lessons
- Use `expand_account` to ensure account group expansion when `account_expanded` is missing
- Leverage existing `account_index` and `dictionary_attached` from starting_stock
- Apply `map_lines` directly to generate `mapped_rows` without unnecessary aggregations
- Publish only when `mapped_rows` is confirmed in `available_outputs`

## Execution Checklist
- [ ] Inspect available outputs to confirm `account_expanded` is present (required for mapping)
- [ ] If `account_expanded` is missing: Execute `expand_account` to open the account group
- [ ] Verify `account_index` and `dictionary_attached` are available from starting_stock
- [ ] Apply `map_lines` to assign reporting lines to each original posting using expanded account structure
- [ ] Inspect worksheet to confirm `mapped_rows` is generated with separate entries preserved
- [ ] Publish when `mapped_rows` is complete and meets deliverable requirements

## Cautions
- Avoid expanding multiple groups (e.g., store/period) unless required by deliverable
- Ensure no merging of separate year-end adjustment entries during mapping
- Do not apply aggregation tools like `aggregate` unless explicitly needed
- Publication ends the order permanently - confirm `mapped_rows` is complete before final submission

Current observations and environment feedback always override this skill.