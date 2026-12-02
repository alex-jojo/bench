# Ledger Close Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line through group expansions, account indexing, line mapping, and aggregation.

## Possible Strategies
1. Load account dictionary for mapping (load_dictionary)
2. Expand store → period → account groups sequentially (expand_store, expand_period, expand_account)
3. Index accounts to create supplier linkage (index_accounts)
4. Map original postings to reporting lines (map_lines)
5. Aggregate mapped data into store totals (aggregate)
6. Publish final signed totals (publish)

## Retrieved Lessons
- Use sequential group expansion (store → period → account) to generate source_rows
- Require account dictionary attachment for proper mapping
- Index accounts before mapping to create supplier linkage
- Aggregate mapped rows into store totals using grouping keys
- Verify all group expansions complete before mapping operations

## Execution Checklist
1. **Load Dictionary**  
   - Use `load_dictionary` to attach account dictionary  
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand Groups**  
   - Apply `expand_store` to open store group  
   - Confirm `store_expanded` in `available_outputs`  
   - Apply `expand_period` to open period group  
   - Confirm `period_expanded` in `available_outputs`  
   - Apply `expand_account` to open account group  
   - Confirm `account_expanded` in `available_outputs`

3. **Index Accounts**  
   - Execute `index_accounts` to create `account_index`  
   - Verify `account_index` appears in `available_outputs`

4. **Map Lines**  
   - Run `map_lines` to assign reporting lines  
   - Confirm `mapped_rows` in `available_outputs`

5. **Aggregate Totals**  
   - Apply `aggregate` to produce `store_totals`  
   - Verify `store_totals` appears in `available_outputs`

6. **Publish**  
   - Use `publish` to submit worksheet with `store_totals`  
   - Confirm publication succeeds with `terminal.task_success: true`

## Cautions
- Ensure all group expansions complete before mapping operations  
- Verify work units remain sufficient (7 available)  
- Avoid reusing operations already performed by supplier  
- Check `available_outputs` after each step  
- Sequence is critical: expansion → indexing → mapping → aggregation  
- Do not proceed if any prerequisite output is missing  

Current observations and environment feedback always override this skill.