# Supplier Application Review Checker  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating checks (A-F) against attributes (data_access, settlement_channel, etc.) and submitting a report with findings.  

## Possible Strategies  
1. Use the `inspect` function for each check (A-F) to determine applicability and findings.  
2. Map checks to attributes:  
   - **Check B** applies if `data_access` is **personal**.  
   - **Check C** applies if `settlement_channel` is **direct**.  
   - **Check E** applies if `data_access` is **personal**.  
   - **Check A** is **always required** (per R05).  
   - **Check D** applies if `settlement_channel` is **platform** (not applicable here).  
   - **Check F** applies if `onsite_service` is **true** (not applicable here).  
3. Submit report with `approve` if all findings are consistent, else `request_changes`.  

## Retrieved Lessons  
- **supplier-review-policy-framework**: Checks are Boolean functions of up to two attributes (e.g., `data_access` + `settlement_channel`).  
- **multi-select-pr03-r05**: Confirms **Check A** is always required, **Check B** and **Check E** when `data_access` is **personal**, **Check C** when `settlement_channel` is **direct**.  
- **multi-select-pr03-r09**: Validates `Check B` and `Check C` applicability based on `data_access` and `settlement_channel`.  

## Execution Checklist  
1. **Call `inspect(application_id, check_id)`** for **Check A, B, C, E** (based on current attributes: `data_access=personal`, `settlement_channel=direct`).  
2. **Filter checks** based on attributes:  
   - Skip **Check D** (platform channel not applicable).  
   - Skip **Check F** (`onsite_service=false`).  
3. **Compile findings** into a report with `submit_report(application_id, report)`, including only applicable checks (A, B, C, E).  
4. **Decision logic**:  
   - Use `approve` if all findings are `consistent`.  
   - Use `request_changes` if any finding is defective (e.g., `data_terms_missing` for Check E).  

## Cautions  
- Do not assume check applicability without inspecting; use the tool to confirm.  
- Ensure each check is included once in the report with its evidence ID.  
- Respect the 12-call budget: reserve final call for submission.  
- If `onsite_service` is false, **skip Check F**.  

Current observations and environment feedback always override this skill.