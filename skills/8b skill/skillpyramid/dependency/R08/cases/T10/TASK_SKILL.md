# Ledger Close: Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and reporting line by expanding required groups, mapping lines to reporting dimensions, and aggregating data using available outputs.

## Possible Strategies
1. Expand the store group to unlock store-level keys for aggregation
2. Map original postings to reporting lines using the attached dictionary and expanded groups
3. Aggregate mapped data into store_totals with period/store/reporting line grouping

## Retrieved Lessons
- **Expand store group first**: Using `expand_store` to materialize store-level keys (from dependency-r08-r07)
- **Map lines with dictionary**: Requires `dictionary_attached` and expanded groups (from dependency-r08-r05)
- **Aggregate after mapping**: Use `aggregate` to produce `store_totals` with required grouping (from dependency-r08-r07)

## Execution Checklist
1. **Expand Store Group**:  
   - Use `expand_store` to produce `store_expanded`  
   - Verify `store_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

2. **Map Lines**:  
   - Apply `map_lines` to assign reporting lines using `dictionary_attached` and `store_expanded`  
   - Confirm `mapped_rows` is available in `available_outputs`  
   - Cost: 1 call, 1 work unit  

3. **Aggregate Totals**:  
   - Use `aggregate` to produce `store_totals` with period/store/reporting line grouping  
   - Ensure `store_totals` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

4. **Publish**:  
   - Call `publish` when `store_totals` is available and work units remain  
   - Verify `store_totals` matches required schema before submission  
   - Cost: 0 calls, 0 work units  

## Cautions
- **Single-use operations**: Reapplying `expand_store` or `map_lines` voids the candidate  
- **Prerequisites**: Ensure `dictionary_attached` is present before mapping  
- **Work unit limits**: 5 work units available - 3 steps will consume 3 units  
- **Group expansion order**: Store expansion must occur before mapping  
- **Missing outputs**: If `store_expanded` fails to materialize, the candidate is voided  

Current observations and environment feedback always override this skill.