# Conditional Supplier Check Application  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation  

## Possible Strategies  
Evaluate each check against the supplier's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability, then execute inspections and compile findings for submission.  

## Retrieved Lessons  
- **conditional-supplier-check-application**: Attribute-based conditional checks for supplier applications  
- **multi-select-pr08-r18**: Supplier application review with attribute-specific triggers (e.g., Check C applies when `settlement_channel = direct`, Check E when `data_access = personal`)  
- **multi-select-pr08-r05**: Check D applies when `settlement_channel = platform`, Check F when `onsite_service = true`  

## Execution Checklist  
1. **Identify applicable checks** based on the current application's attributes:  
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel = direct` (current value: `direct`)  
   - **Check E (Data processing terms)**: Apply if `data_access = personal` (current value: `personal`)  
   - **Check A (Entity identity)**: Apply if `supplier_tier = premium` (current value: `standard`) → **Unresolved**; apply based on prior examples  
   - **Check B (Account ownership)**: Apply if `data_access = personal` (current value: `personal`)  
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service = true` (current value: `false`) → Skip  
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel = platform` (current value: `direct`) → Skip  

2. **Inspect applicable checks** using `inspect(application_id, check_id)` for:  
   - Check A, B, C, E  

3. **Compile findings** with `evidence_id` from observations.  

4. **Submit report** with `submit_report(application_id, report)`:  
   - Include all applicable checks (A, B, C, E) with findings and evidence IDs  
   - Decision: `approve` if all findings are `consistent`; `request_changes` if any finding is defective  

## Cautions  
- **Check A and B**: May require further validation if attributes change (e.g., `supplier_tier` or `data_access`)  
- **Strict budget compliance**: Use only 11 calls for inspections and 1 for submission (total 12)  
- **Defective material**: Inspect even if findings are inconsistent to ensure completeness  

Current observations and environment feedback always override this skill.