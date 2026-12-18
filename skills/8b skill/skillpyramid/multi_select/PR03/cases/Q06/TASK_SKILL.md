# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier applications by determining applicable checks based on attributes (settlement_channel, data_access, supplier_tier, etc.), inspect required checks, and submit a report with findings and decision.  

## Possible Strategies  
1. **Always execute Check A (Entity Identity)** to verify applicant name matches credential.  
2. **Conditionally inspect other checks** based on attribute values:  
   - **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`  
   - **Check E (Data Processing Terms)** if `data_access != "none"`  
   - **Check B (Account Ownership)** if `supplier_tier == "premium"`  
   - **Check F (Onsite Staff Credentials)** if `onsite_service == true`  
3. **Collect findings** from all applicable checks.  
4. **Submit report**: Use `approve` if all applicable checks are consistent; use `request_changes` if any defective findings exist.  

## Retrieved Lessons  
- **Check A is mandatory** for all applications (from multi-select-pr03-r17, multi-select-pr03-r19).  
- **Check D is required** when `settlement_channel == "platform"` (from multi-select-pr03-r17).  
- **Conditional checks depend on attributes** (from multi-select-pr03-r07, multi-select-pr03-r19).  

## Execution Checklist  
1. **Inspect Check A** using `inspect("P1", "A")` to verify entity identity.  
2. **Check if settlement_channel is "platform"** (current value: platform) → **Inspect Check D** using `inspect("P1", "D")`.  
3. **Check if data_access is not "none"** (current value: none) → **Skip Check E**.  
4. **Check if supplier_tier is "premium"** (current value: standard) → **Skip Check B**.  
5. **Check if onsite_service is true** (current value: false) → **Skip Check F**.  
6. **Collect findings** from all inspected checks.  
7. **Submit report** using `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`.  

## Cautions  
- **Check A must always execute first**; no attribute overrides its requirement.  
- **Conditional checks depend strictly on attribute values** (e.g., Check D only applies to platform settlements).  
- **Do not skip Check A** even if other checks are irrelevant.  
- **Budget limits apply**: Reserve one call for submission.  

Current observations and environment feedback always override this skill.