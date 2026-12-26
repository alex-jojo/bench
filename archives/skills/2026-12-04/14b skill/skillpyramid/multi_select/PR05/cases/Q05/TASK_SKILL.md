# Supplier Application Review - Conditional Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using conditional attribute-based checks for PR01_multi_v1 environment  

## Possible Strategies  
1. Map each check (A-F) to its applicable attributes based on the supplier profile  
2. Execute inspect calls for applicable checks in parallel  
3. Compile findings and evidence IDs from inspection results  
4. Make final decision based on presence of defective findings  

## Retrieved Lessons  
- Use attribute combinations to determine check applicability (supplier-application-review-policy-attribute-based)  
- Always use the inspect tool for each check and submit findings via submit_report (multi-select-pr05-r18)  

## Execution Checklist  
1. Use application_id "P1" for all calls  
2. For each applicable check:  
   a. Call inspect("P1", check_id)  
   b. Record finding and evidence_id from response  
3. Submit report with:  
   a. All applicable checks (A-F) with their findings and evidence_ids  
   b. Decision: approve if all findings are consistent, otherwise request_changes  

## Cautions  
- Limited to 12 total calls (including submission)  
- Must use exact check_id enums (A-F) and finding enums from tool definitions  
- Must complete all applicable checks even if defects are found  
- Must reserve 1 call for final submission  

Current observations and environment feedback always override this skill.