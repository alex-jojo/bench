# Ledger Close: Year-End Totals with Adjustment Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce signed store totals per period and reporting line while preserving year-end adjustment batch entries as separate, unaggregated records.

## Possible Strategies
1. Load account dictionary to enable indexing
2. Index source accounts to supplier keys
3. Map source rows to reporting lines using expanded groups
4. Aggregate mapped rows into store_totals by period/store/reporting line
5. Publish final worksheet with adjustment entries preserved

## Retrieved Lessons
- Use `load_dictionary` first to attach account dictionary (missing in starting_stock)
- Reuse `index_accounts` to create mapping reference
- Apply `map_lines` with pre-expanded groups (already available in starting_stock)
- Aggregate using `aggregate` to produce store_totals
- Ensure adjustment entries remain unaggregated by maintaining source_rows integrity

## Execution Checklist
1. **Check Dictionary Attachment**:  
   - Inspect available_outputs  
   - If `dictionary_attached` missing → Use `load_dictionary`

2. **Index Accounts**:  
   - Execute `index_accounts` to create `account_index`  
   - Verify `account_index` appears in available_outputs

3. **Map Source Rows**:  
   - Execute `map_lines` to produce `mapped_rows`  
   - Confirm `mapped_rows` materializes with adjustment entries preserved

4. **Aggregate Totals**:  
   - Execute `aggregate` to generate `store_totals`  
   - Validate totals include signed amounts per period/store/reporting line

5. **Publish Deliverable**:  
   - Execute `publish` to submit worksheet  
   - Confirm publication succeeds with adjustment entries remaining as separate records

## Cautions
- Do not expand groups unnecessarily (already expanded in starting_stock)
- Ensure `map_lines` includes adjustment entries in `mapped_rows`
- Verify `aggregate` does not merge adjustment batch entries
- Monitor work_units (4 available) and remaining_calls (6)
- Preserve `source_rows` integrity through all processing steps

Current observations and environment feedback always override this skill.