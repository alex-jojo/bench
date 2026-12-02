# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals (`store_totals`) across periods and reporting lines by expanding groupings, mapping source data, and aggregating results.

## Possible Strategies
1. Verify dictionary attachment and account indexing prerequisites
2. Expand period, account, and store groups
3. Map source rows to reporting lines using account index
4. Aggregate totals by period/store/reporting line
5. Publish final store_totals output

## Retrieved Lessons
- **group-expansion-indexing-prerequisites**: Requires expanding period/account/store groups and creating account index before mapping
- **dependency-r07-r07**: Must execute group expansion/indexing first, then map_lines, then aggregate
- **dependency-r07-r12**: Ensure `load_dictionary` is applied before `index_accounts` (already satisfied by starting_stock)

## Execution Checklist
- [ ] Inspect available_outputs to confirm `account_index` and `dictionary_attached` are present
- [ ] Expand period group (`expand_period`) if `period_expanded` missing
- [ ] Expand account group (`expand_account`) if `account_expanded` missing
- [ ] Expand store group (`expand_store`) if `store_expanded` missing
- [ ] Execute `map_lines` to generate `mapped_rows` using `account_index` and `dictionary_attached`
- [ ] Inspect `available_outputs` to confirm `mapped_rows` exists
- [ ] Execute `aggregate` to produce `store_totals`
- [ ] Inspect `available_outputs` to confirm `store_totals` meets delivery requirements
- [ ] Execute `publish` when worksheet satisfies target deliverable

## Cautions
- Do not proceed with mapping until all group expansions are complete
- Verify `account_index` is available before mapping operations
- Monitor work_unit consumption during aggregation (minimum 2 calls required)
- Confirm `store_totals` matches delivery requirements before publishing
- Cannot reuse expanded groups or account index after they are consumed

Current observations and environment feedback always override this skill.