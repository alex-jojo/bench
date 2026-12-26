# Supplier Application Review Checker  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and decision-making based on inspection findings  

## Possible Strategies  
1. Evaluate each check (A-F) against the application's attributes  
2. Use inspect tool to gather findings and evidence IDs  
3. Compile findings into report with approve/request_changes decision  

## Retrieved Lessons  
- **multi-select-pr10-r02**: Check A/B apply when `supplier_tier = premium` (current case). Check E applies when `data_access = personal` (current case).  
- **multi-select-pr10-r07**: Check D applies when `settlement_channel = platform` (current case).  
- **multi-select-pr10-r09**: Report structure must include only applicable checks with findings and evidence IDs.  

## Execution Checklist  
1. **Inspect applicable checks** based on current attributes:  
   - **Check A (Entity identity)**: `supplier_tier = premium` → inspect.  
   - **Check B (Account ownership)**: `supplier_tier = premium` → inspect.  
   - **Check D (Platform payment authorization)**: `settlement_channel = platform` → inspect.  
   - **Check E (Data processing terms)**: `data_access = personal` → inspect.  
   - **Skip Check C** (`settlement_channel ≠ direct`).  
   - **Skip Check F** (`onsite_service = false`).  

2. **For each inspected check**:  
   - Call `inspect(application_id, check_id)`.  
   - Record `finding` (e.g., `consistent`, `platform_authorization_invalid`) and `evidence_id`.  

3. **Analyze findings**:  
   - If **any** finding is defective (e.g., `data_terms_missing`, `subject_identity_mismatch`), set decision to `request_changes`.  
   - If **all** findings are `consistent`, set decision to `approve`.  

4. **Submit report**:  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` for applicable checks.  
     - `decision`: `approve` or `request_changes`.  

## Cautions  
- **Never assume** check applicability based on check name (e.g., Check D does not apply for `direct` settlements).  
- **Respect tool call budget**: Max 12 calls (inspect 4 checks + 1 submit = 5 calls).  
- **Avoid duplicates**: Include each applicable check **once** in the report.  
- **Validate findings**: Decision must strictly follow inspection results (e.g., `request_changes` if any defective finding).  

Current observations and environment feedback always override this skill.