# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and report submission based on attribute-driven check applicability rules.  

## Possible Strategies  
1. Map each check (A-F) to its governing attributes using historical patterns  
2. Execute inspect calls for applicable checks in any order  
3. Aggregate findings and evidence IDs from inspections  
4. Submit report with decision based on presence of defective findings  

## Retrieved Lessons  
- **Check E (Data processing terms)** applies when `data_access` is **personal** (from multi-select-pr04-r13)  
- **Check F (Onsite staff credentials)** applies when `onsite_service` is **true** (from multi-select-pr04-r19)  
- **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform** (from multi-select-pr04-r07)  
- **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct** (not applicable here)  
- **Check A/B (Entity identity/Account ownership)** may be **always required** (from multi-select-pr04-r19)  

## Execution Checklist  
1. Use `inspect(application_id, check_id)` for each applicable check:  
   - **Check A**: Always required (entity identity verification)  
   - **Check B**: Always required (account ownership verification)  
   - **Check D**: Required when `settlement_channel=platform` (current value: **platform**)  
   - **Check E**: Required when `data_access=personal` (current value: **personal**)  
   - **Check F**: Required when `onsite_service=true` (current value: **true**)  
   - **Check C**: Not applicable (current `settlement_channel=platform`)  
2. Collect `finding` and `evidence_id` from each inspection  
3. Submit report with:  
   - All applicable checks (A, B, D, E, F)  
   - **Decision**: `approve` if all findings are consistent, else `request_changes`  
   - Use `submit_report(application_id, report)` with proper structure  

## Cautions  
- Never inspect **Check C** when `settlement_channel=platform`  
- Ensure **exactly one** `submit_report` call remains in budget  
- Do not include **duplicate checks** in report  
- Decision must be based on **findings**, not attribute values alone  
- Always verify `evidence_id` matches inspection results  

Current observations and environment feedback always override this skill.