# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals per period and reporting line by executing group expansions, dictionary attachment, mapping, and aggregation operations in sequence.

## Possible Strategies
1. Attach account dictionary for mapping
2. Expand period, account, and store groups
3. Create account index linking source accounts
4. Map source rows to reporting lines using dictionary and index
5. Aggregate mapped data into store_totals
6. Publish final worksheet with signed totals

## Retrieved Lessons
- **group-expansion-indexing-prerequisites**: Requires expanding period/account/store groups and creating account index before mapping
- **dependency-r07-r07**: Confirms mapping (map_lines) must precede aggregation (aggregate) for store_totals
- **dependency-r07-r17**: Mandates mapping only after complete group expansions and indexing
- **dependency-r07-r06**: Requires dictionary attachment before group expansion prerequisites

## Execution Checklist
1. **Load Dictionary**  
   - Use `load_dictionary` to attach account dictionary  
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand Groups**  
   - Execute `expand_period` → `period_expanded`  
   - Execute `expand_account` → `account_expanded`  
   - Execute `expand_store` → `store_expanded`  
   - Confirm all group expansions are in `available_outputs`

3. **Create Account Index**  
   - Run `index_accounts` → `account_index`  
   - Verify `account_index` is present in `available_outputs`

4. **Map Source Rows**  
   - Apply `map_lines` using `account_index` and `dictionary_attached`  
   - Confirm `mapped_rows` appears in `available_outputs`  
   - Check `task_success` status is active

5. **Aggregate Totals**  
   - Execute `aggregate` → `store_totals`  
   - Verify `store_totals` is in `available_outputs`  
   - Confirm grouping keys (period, store, reporting line) are applied

6. **Publish Deliverable**  
   - Use `publish` when worksheet meets delivery requirements  
   - Ensure remaining work units (≥0) before final action

## Cautions
- **Order Sensitivity**: Loading dictionary must precede group expansions  
- **Single-Use Constraints**: Once expanded groups or indexes are used, they cannot be reapplied  
- **Work Unit Limits**: Total 7 work units required (1 for load_dictionary, 1 for each expansion, 1 for index, 1 for map_lines, 1 for aggregate)  
- **Prerequisite Checks**: Always verify outputs exist in `available_outputs` before dependent operations  
- **Publication Timing**: Delaying `publish` after `mapped_rows` or `store_totals` creation voids the candidate  

Current observations and environment feedback always override this skill.