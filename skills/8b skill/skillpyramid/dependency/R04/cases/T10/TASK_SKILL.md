# Ledger Close: Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals (`store_totals`) grouped by period and reporting line using a base worksheet, account dictionary, and required group expansions.

## Possible Strategies
1. Expand store, account, and period groups to unlock source data
2. Map source rows to reporting lines using dictionary and expanded groups
3. Aggregate mapped data into store-level totals
4. Publish final output when requirements are met

## Retrieved Lessons
- **dependency-r04-r17**: Store expansion must precede dictionary attachment and mapping
- **dependency-r04-r10**: Mapping requires account/period expansions and dictionary attachment
- **dependency-r04-r08**: Store/account/period expansions unlock source rows for processing

## Execution Checklist
1. **Expand Store Group**  
   - Execute `expand_store` to produce `store_expanded`  
   - Verify `store_expanded` appears in `available_outputs` via `inspect`

2. **Expand Account Group**  
   - Execute `expand_account` to produce `account_expanded`  
   - Confirm `account_expanded` is available using `inspect`

3. **Expand Period Group**  
   - Execute `expand_period` to produce `period_expanded`  
   - Validate `period_expanded` presence with `inspect`

4. **Map Source Rows to Reporting Lines**  
   - Execute `map_lines` using existing `dictionary_attached` and expanded groups  
   - Ensure `mapped_rows` appears in `available_outputs` after mapping

5. **Aggregate Totals**  
   - Execute `aggregate` to produce `store_totals`  
   - Verify `store_totals` is available via `inspect`  
   - Confirm grouping keys match target requirements (period, store, reporting line)

6. **Publish Final Output**  
   - Execute `publish` when `store_totals` meets deliverable criteria  
   - Ensure remaining work units (≥1) are available for publication

## Cautions
- Do not reapply expansions after they've been used (single-use processing)
- Verify `mapped_rows` contains required reporting line assignments
- Monitor work unit consumption during aggregation
- Ensure `store_expanded` is available before mapping
- Confirm `aggregate` grouping keys match target requirements
- Do not proceed without all required expansions (store, account, period)
- Check `available_outputs` after each operation using `inspect`

Current observations and environment feedback always override this skill.