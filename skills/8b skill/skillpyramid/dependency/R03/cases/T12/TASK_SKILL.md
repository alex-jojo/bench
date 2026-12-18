# Map Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using group expansion and mapping workflows, ensuring year-end adjustment entries are preserved as separate entries with equal signed amounts.

## Possible Strategies
1. Expand missing account and period groups to unlock source data
2. Use existing account index and dictionary attachment for mapping
3. Apply mapping tool to generate mapped_rows
4. Publish final worksheet with mapped_rows

## Retrieved Lessons
- Use `expand_account` and `expand_period` to unlock source data when missing
- Leverage existing `account_index` and `dictionary_attached` for mapping
- Apply `map_lines` directly after group expansions
- Ensure no redundant expansions of already present `store_expanded`

## Execution Checklist
- [ ] Inspect available_outputs to confirm `account_expanded` and `period_expanded` are missing
- [ ] Execute `expand_account` to produce `account_expanded` (1 call, 1 work unit)
- [ ] Execute `expand_period` to produce `period_expanded` (1 call, 1 work unit)
- [ ] Verify `account_expanded` and `period_expanded` appear in available_outputs
- [ ] Execute `map_lines` to assign reporting lines to original postings (1 call, 1 work unit)
- [ ] Confirm `mapped_rows` appears in available_outputs
- [ ] Execute `publish` to submit worksheet with `mapped_rows` (1 call, 0 work units)

## Cautions
- Avoid expanding `store_expanded` as it's already present in starting_stock
- Ensure dictionary attachment remains active throughout mapping
- Preserve original entries with equal signed amounts by avoiding aggregation
- Monitor work unit consumption (max 3 units for expansion + mapping)
- Do not apply `aggregate` as it produces unrelated `store_totals`

Current observations and environment feedback always override this skill.