# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare and deliver original postings with period, store, source account, and signed amount by expanding required groups and ensuring source_rows availability.

## Possible Strategies
1. Expand account and period groups to unlock mapping capabilities
2. Index source accounts using supplier record keys
3. Map original postings to reporting lines with required metadata
4. Verify source_rows availability before publication

## Retrieved Lessons
- Expand store, account, and period groups sequentially to make source_rows available for publication
- Use expand-group for atomic group expansion when needed
- Ensure dictionary_attached is available for account expansion
- Avoid redundant expansions since store_expanded is already present

## Execution Checklist
1. **Expand Account Group**: Apply `expand_account` to generate `account_expanded`  
   - Check `account_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

2. **Expand Period Group**: Apply `expand_period` to generate `period_expanded`  
   - Check `period_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

3. **Inspect Outputs**: Use `inspect` to confirm `source_rows` is in `available_outputs`  
   - Cost: 1 call, 0 work units  

4. **Publish**: Submit worksheet with `publish` if `source_rows` is available  
   - Cost: 1 call, 0 work units  

## Cautions
- Do not expand store group again since `store_expanded` is already present  
- Verify `dictionary_attached` is available before account expansion  
- Monitor work unit consumption (2 units remaining after expansions)  
- Only publish if `source_rows` is confirmed in `available_outputs`  
- Avoid using `map_lines` or `aggregate` if `source_rows` is directly available  

Current observations and environment feedback always override this skill.