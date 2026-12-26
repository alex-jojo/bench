# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating checks (A-F) against the supplier's profile attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

## Possible Strategies  
1. **Map checks to attributes**: Use the organization's fixed policy to determine which checks apply based on the supplier's profile.  
2. **Inspect checks sequentially**: For each applicable check, call `inspect(application_id, check_id)` to gather findings and evidence IDs.  
3. **Decision logic**: If any applicable check has a defective finding (e.g., `platform_authorization_invalid`), submit `request_changes`. Otherwise, submit `approve`.  

## Retrieved Lessons  
- **multi-select-pr04-r20**:  
  - Check D applies when `settlement_channel = platform`.  
  - Check E applies when `data_access = anonymous` or `personal`.  
  - Check F applies when `onsite_service = true`.  
- **multi-select-pr04-r17**:  
  - Check C applies when `settlement_channel = direct` **and** `settlement_region = overseas`.  
  - Check B may apply when `supplier_tier = premium` (not applicable for `standard`).  
- **multi-select-pr04-r02**:  
  - Check A and B may be always required but lack clear attribute dependencies.  

## Execution Checklist  
1. **Identify applicable checks**:  
   - **Check D**: `settlement_channel = platform` → **Applicable**.  
   - **Check E**: `data_access = anonymous` → **Applicable**.  
   - **Check F**: `onsite_service = true` → **Applicable**.  
   - **Check C**: `settlement_channel = direct` **and** `settlement_region = overseas` → **Not applicable** (channel is `platform`).  
   - **Check B**: `supplier_tier = standard` → **Unresolved** (no evidence for standard tier).  
   - **Check A**: Always required? **Unresolved** (no attribute dependency confirmed).  

2. **Inspect checks**:  
   - Call `inspect("P1", "D")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  
   - For unresolved checks (A, B), defer to further data or omit if untested.  

3. **Compile findings**:  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: "M4"` for Check D).  

4. **Decision logic**:  
   - If any finding is defective (e.g., `platform_authorization_invalid` for Check D), submit `request_changes`.  
   - If all findings are consistent, submit `approve`.  

5. **Submit report**:  
   - Include only applicable checks (D, E, F) with their findings and evidence IDs.  
   - Example:  
     ```json  
     {  
       "checks": [  
         {"check_id": "D", "finding": "platform_authorization_invalid", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "M5"},  
         {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "M6"}  
       ],  
       "decision": "request_changes"  
     }  
     ```  

## Cautions  
- **Do not assume check applicability** from check names alone (e.g., Check B may not apply to `standard` tier).  
- **Validate findings** before submission (e.g., Check F may fail if credentials are invalid).  
- **Respect the tool_call_budget** (max 12 calls). Avoid redundant inspections.  
- **Handle unresolved checks** (A, B) by omitting them unless new evidence emerges.  

Current observations and environment feedback always override this skill.