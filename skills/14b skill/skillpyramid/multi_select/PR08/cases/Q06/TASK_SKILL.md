# Supplier Application Review Logic  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating check applicability based on profile attributes and submitting a report with findings  

## Possible Strategies  
1. Use `inspect(application_id, check_id)` for checks A-F based on supplier profile attributes  
2. Evaluate each check's applicability using:  
   - **Check A**: Applicable if `supplier_tier == "standard"` (observed in R15)  
   - **Check B**: Applicable if `settlement_region == "overseas"` (not applicable here)  
   - **Check C**: Applicable if `settlement_channel == "direct"` (not applicable here)  
   - **Check D**: Applicable if `settlement_channel == "platform"` (observed in R15, R17)  
   - **Check E**: Applicable if `data_access != "none"` (not applicable here)  
   - **Check F**: Applicable if `onsite_service == true` (not applicable here)  
3. Collect findings and evidence IDs from inspections  
4. Submit report with:  
   - All applicable checks (A, D in this case) with findings and evidence IDs  
   - Decision: `approve` if all findings are "consistent", `request_changes` if any finding is defective  

## Retrieved Lessons  
- **multi-select-pr08-r15**: Check A applies to `supplier_tier == "standard"`; Check D applies to `settlement_channel == "platform"`  
- **multi-select-pr08-r14**: Check C applies only to `settlement_channel == "direct"`; Check F applies only to `onsite_service == true`  
- **multi-select-pr08-r17**: Check D is required for `settlement_channel == "platform"`; Check A is required for `onsite_service == true` (not applicable here)  

## Execution Checklist  
1. Use `inspect("P1", "A")` and `inspect("P1", "D")` for applicable checks  
2. For each inspection:  
   - Record `finding` (e.g., "consistent" or "defective") and `evidence_id`  
   - Use returned values in the report  
3. Submit report with:  
   - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` for A and D  
   - `decision`:  
     - `approve` if both findings are "consistent"  
     - `request_changes` if any finding is defective (e.g., "platform_authorization_invalid")  

## Cautions  
- Never assume check applicability based on check name alone (e.g., Check B is not required for domestic settlements)  
- Complete all applicable checks even if material defects are found (e.g., inspect A and D regardless of findings)  
- Stay within 12 tool calls (inspect A, D, and submit report)  

Current observations and environment feedback always override this skill.