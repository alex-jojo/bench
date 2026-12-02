# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` containing one original posting per row with period, store, source account, and signed amount details by expanding groups and mapping lines.

## Possible Strategies
1. Expand store group to unlock store-level data
2. Expand period group to include period information
3. Expand account group to map source accounts
4. Map lines to associate postings with metadata
5. Verify `source_rows` existence via inspection
6. Publish final output when requirements are met

## Retrieved Lessons
- **dependency-r10-r08**: Sequential expansion of store → period → account groups is required for data structure access
- **expand-group**: Direct group expansion produces `store_expanded`, `period_expanded`, or `account_expanded` outputs
- **dependency-r10-r20**: Account/period expansion directly generates `source_rows` when dictionary is attached

## Execution Checklist
1. **Expand Store Group**  
   - Use `expand_store` to produce `store_expanded`  
   - Verify `store_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

2. **Expand Period Group**  
   - Use `expand_period` to produce `period_expanded`  
   - Verify `period_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

3. **Expand Account Group**  
   - Use `expand_account` to produce `account_expanded`  
   - Verify `account_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

4. **Map Lines**  
   - Use `map_lines` to assign reporting lines to postings  
   - Verify `mapped_rows` replaces `source_rows` in `available_outputs`  
   - Cost: 1 call, 1 work unit  

5. **Publish**  
   - Use `publish` when `source_rows` meets deliverable requirements  
   - Confirm publication succeeds with `terminal.task_success: true`  
   - Cost: 0 calls, 0 work units  

## Cautions
- Work units are limited (3 available) - use efficiently
- Group expansions must occur before mapping
- Verify each expansion's output existence before proceeding
- Publication requires exact `source_rows` match
- Cannot reuse operations already performed by supplier
- Do not apply operations with missing prerequisites
- Remaining calls: 5 - plan operations to stay within limit