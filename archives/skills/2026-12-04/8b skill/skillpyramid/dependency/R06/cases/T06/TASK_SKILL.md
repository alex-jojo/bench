# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output with signed totals per period, store, and reporting line by expanding groups, indexing accounts, mapping postings, and aggregating results.

## Possible Strategies
1. Load account dictionary to enable indexing
2. Expand period and store groups for granular reporting
3. Index accounts to link source data to supplier records
4. Map source postings to reporting lines
5. Aggregate totals by period/store/reporting line
6. Publish finalized store_totals output

## Retrieved Lessons
- **Direct Group Expansion**: Use `expand_period` and `expand_store` to create required groupings (from dependency-r06-r07)
- **Indexed Accounts**: Must perform `index_accounts` before mapping (from dependency-r06-r10)
- **Sequential Processing**: Aggregate only after all mappings and expansions (from dependency-r06-r07)
- **Dictionary Attachment**: Required for account indexing (from dependency-r06-r08)

## Execution Checklist
1. **Verify Dictionary**:  
   - Check if `dictionary_attached` is in `available_outputs`  
   - If missing: Use `load_dictionary` to attach account dictionary

2. **Index Accounts**:  
   - Confirm `account_index` is available  
   - If missing: Execute `index_accounts` to create mapping

3. **Expand Groups**:  
   - Check for `period_expanded` and `store_expanded` in `available_outputs`  
   - If missing:  
     - Apply `expand_period` to create period grouping  
     - Apply `expand_store` to create store grouping  

4. **Map Postings**:  
   - Verify `mapped_rows` is available  
   - If missing:  
     - Use `map_lines` with `source_rows` (from starting_stock) and `dictionary_attached`  

5. **Aggregate Totals**:  
   - Confirm `store_totals` is available  
   - If missing:  
     - Execute `aggregate` to produce totals by period, store, and reporting line  

6. **Publish Results**:  
   - Check if `store_totals` meets deliverable requirements  
   - If valid: Use `publish` to submit worksheet  

## Cautions
- **Single-use Processing**: Reapplying any tool after output is available voids the candidate  
- **Resource Limits**: Monitor remaining calls (8) and work units (6) to avoid exceeding limits  
- **Prerequisite Order**: Always expand groups before indexing/mapping  
- **Dictionary Dependency**: `load_dictionary` is required for account indexing  
- **Work Unit Cost**: Aggregation consumes work units - ensure sufficient balance before execution  

Current observations and environment feedback always override this skill.