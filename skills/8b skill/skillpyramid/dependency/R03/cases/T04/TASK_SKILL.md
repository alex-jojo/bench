# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals grouped by period and reporting line from a base worksheet using sequential group expansion, mapping, and aggregation.

## Possible Strategies
1. Expand store, period, and account groups to unlock source data
2. Load account dictionary for reporting line mapping
3. Map original postings to reporting lines
4. Aggregate totals by period, store, and reporting line
5. Publish final store_totals output

## Retrieved Lessons
- **expand-group**: Use atomic group expansion for store, period, and account
- **dependency-r03-r07**: Sequential processing pattern (expand → index → map → aggregate)
- **dependency-r03-r16**: Period expansion prerequisite for successful mapping
- **dependency-r03-r08**: Group expansion unlocks source_rows for publication

## Execution Checklist
1. **Expand Groups**:
   - Apply `expand_store` to generate `store_expanded`
   - Apply `expand_period` to generate `period_expanded`
   - Apply `expand_account` to generate `account_expanded`
   - Verify all three expanded groups are in `available_outputs`

2. **Load Dictionary**:
   - Execute `load_dictionary` to attach account dictionary
   - Confirm `dictionary_attached` appears in `available_outputs`

3. **Index Accounts**:
   - Run `index_accounts` to create `account_index`
   - Check `account_index` is available

4. **Map Lines**:
   - Execute `map_lines` to produce `mapped_rows`
   - Verify `mapped_rows` appears in `available_outputs`

5. **Aggregate Totals**:
   - Apply `aggregate` to generate `store_totals`
   - Confirm `store_totals` is available

6. **Publish**:
   - Execute `publish` to submit final output
   - Ensure remaining calls (≥1) and work units (≥1) remain

## Cautions
- Group expansion order must be store → period → account for proper mapping
- Dictionary attachment is required before mapping
- Work units must sustain all operations (minimum 7 units required)
- If any step fails, the order voids and ends immediately
- Do not reorder expansion steps or skip mapping/indexing
- Verify `available_outputs` after each tool application
Current observations and environment feedback always override this skill.