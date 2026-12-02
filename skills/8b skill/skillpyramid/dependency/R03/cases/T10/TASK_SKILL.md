# Generate Store Totals

## Purpose
Produce the `store_totals` deliverable by expanding necessary groups, mapping lines to reporting structure, and aggregating totals by period/store.

## Possible Strategies
1. Verify `account_expanded` exists (expand_account if missing)
2. Ensure `period_expanded` is available (expand_period after account expansion)
3. Confirm `mapped_rows` exists (map_lines using existing account_index)
4. Execute `aggregate` to produce `store_totals`
5. Publish final output

## Retrieved Lessons
- **dependency-r03-r07**: Aggregate workflow requires sequential expansion and mapping
- **period-expansion-requires-account-expansion**: Account expansion must precede period expansion
- **dependency-r03-r05**: Mapping requires account expansion, indexing, and period expansion
- **dependency-r03-r08**: Group expansions (account, period, store) unlock source_rows publication

## Execution Checklist
1. **Check account_expanded**:  
   - If missing: Apply `expand_account` (produces `account_expanded`)  
   - Cost: 1 call + 1 work unit  

2. **Expand period group**:  
   - Apply `expand_period` (produces `period_expanded`)  
   - Cost: 1 call + 1 work unit  

3. **Map lines to reporting structure**:  
   - Apply `map_lines` (produces `mapped_rows`)  
   - Cost: 1 call + 1 work unit  

4. **Aggregate totals**:  
   - Apply `aggregate` (produces `store_totals`)  
   - Cost: 1 call + 1 work unit  

5. **Publish deliverable**:  
   - Use `publish` when `store_totals` appears in `available_outputs`  
   - Cost: 1 call (no work unit cost)  

## Cautions
- **Single-use operations**: Reapplying any expansion tool voids the candidate  
- **Prerequisite validation**: Ensure `account_expanded` exists before expanding period  
- **Work unit limits**: Total operations cost 4 work units (5 available)  
- **Call limits**: Total operations cost 4 calls (7 remaining)  
- **Order dependency**: Period expansion requires account expansion  
- **Mapping dependency**: `map_lines` needs `account_index` (already in starting_stock)  

Current observations and environment feedback always override this skill.