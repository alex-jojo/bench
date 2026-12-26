# Supplier Application Check Selector  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which checks (A-F) are applicable to the current supplier application based on public attributes and execute inspections accordingly.  

## Possible Strategies  
1. Map each check to its triggering attributes using the organization's fixed policy.  
2. Evaluate applicability using the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
3. Execute inspections for applicable checks using the `inspect` function.  
4. Submit a final report with findings and a decision.  

## Retrieved Lessons  
- From **supplier-review-policy-based-on-public-attributes**: Each check is a Boolean function of at most two public attributes.  
- From **multi-select-pr11-r07**: Check C applies when `settlement_channel` is direct; Check F applies when `onsite_service` is true.  
- From **multi-select-pr11-r12**: Check E applies when `data_access` is not "none"; Check D applies when `settlement_channel` is platform.  

## Execution Checklist  
1. **Evaluate check applicability**:  
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel` is **direct** (current value: direct).  
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service` is **true** (current value: true).  
   - **Check E (Data processing terms)**: Do not apply if `data_access` is **none** (current value: none).  
   - **Check D (Platform payment authorization)**: Do not apply if `settlement_channel` is **direct** (current value: direct).  
   - **Check A/B**: No clear dependency on current attributes; assume **inapplicable** unless further data confirms otherwise.  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)` for **C** and **F**.  
   - Record `finding` and `evidence_id` from the response.  

3. **Submit report**:  
   - Include only applicable checks (**C** and **F**) with their findings and evidence IDs.  
   - Set `decision` to **approve** if all findings are **consistent**; otherwise, use **request_changes**.  

## Cautions  
- Never assume check applicability based on check names alone (e.g., Check A/B may not apply here).  
- Always use the `inspect` function to validate material facts, even for seemingly obvious conditions.  
- Complete all applicable checks even if defects are found.  
- Reserve one final call for report submission to avoid exceeding the 12-call budget.  

Current observations and environment feedback always override this skill.