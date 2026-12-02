# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `store_totals` deliverable by expanding account, period, and store groups, mapping lines to reporting structure, and aggregating with period/store/reporting line grouping keys.

## Possible Strategies
1. Load the account dictionary to ensure mapping accuracy
2. Expand account group to unlock indexing
3. Index accounts to link source accounts to supplier records
4. Expand period and store groups for hierarchical grouping
5. Map lines to reporting structure using indexed accounts and expanded periods
6. Aggregate mapped rows with period, store, and reporting line grouping keys
7. Publish the final `store_totals` output

## Retrieved Lessons
- **dependency-r03-r07**: Aggregate pathway requires account expansion, indexing, mapping, and aggregation
- **period-expansion-requires-account-expansion**: Period expansion depends on account expansion
- **dependency-r03-r05**: Mapping requires account expansion, indexing, and period expansion
- **dependency-r03-r01**: Store expansion requires account expansion as a prerequisite

## Execution Checklist
1. **Check dictionary attachment**:  
   - If `dictionary_attached` not in `available_outputs`, apply `load_dictionary`  
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand account group**:  
   - Apply `expand_account` to generate `account_expanded`  
   - Confirm `account_expanded` is in `available_outputs`

3. **Index accounts**:  
   - Apply `index_accounts` to create `account_index`  
   - Verify `account_index` appears in `available_outputs`

4. **Expand period group**:  
   - Apply `expand_period` to generate `period_expanded`  
   - Confirm `period_expanded` is in `available_outputs`

5. **Map reporting lines**:  
   - Apply `map_lines` to assign reporting lines to source postings  
   - Verify `mapped_rows` appears in `available_outputs`

6. **Aggregate totals**:  
   - Apply `aggregate` to produce `store_totals` with period/store/reporting line grouping  
   - Confirm `store_totals` appears in `available_outputs`

7. **Publish deliverable**:  
   - Use `publish` to submit `store_totals` as the final output  
   - Verify publication completes successfully

## Cautions
- **Single-use operations**: Reapplying any tool voids the candidate  
- **Prerequisite order**: Account expansion must precede period/store expansion and indexing  
- **Resource limits**: Ensure sufficient work units (7 available) for all operations  
- **Missing outputs**: If any prerequisite (e.g., `account_expanded`, `account_index`) is missing, the candidate is void  
- **Irreversible failure**: Skipping any step disrupts the dependency chain and voids the candidate  

Current observations and environment feedback always override this skill.