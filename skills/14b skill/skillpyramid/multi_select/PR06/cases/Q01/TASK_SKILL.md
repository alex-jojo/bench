# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based checks and submit findings for approval or request changes.  

## Possible Strategies  
1. Identify checks based on the supplier's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. Execute inspections for applicable checks using the `inspect` function.  
3. Compile findings and submit a report with `approve` or `request_changes` decision.  

## Retrieved Lessons  
- **multi-select-pr06-r04**: Checks are selected based on attributes like `settlement_channel` (platform) and `data_access` (anonymous).  
- **multi-select-pr06-r05**: Data processing terms (Check E) are required when `data_access` is anonymous.  
- **multi-select-pr06-r16**: Onsite service (Check F) is required when `onsite_service` is true.  
- **multi-select-pr06-r18**: Policy inference requires mapping attributes to checks (e.g., `platform` settlement_channel triggers Check D).  

## Execution Checklist  
1. **Identify applicable checks based on attributes**:  
   - **Check D (Platform payment authorization)**: If `settlement_channel` is **platform**.  
   - **Check E (Data processing terms)**: If `data_access` is **anonymous** or **personal**.  
   - **Check F (Onsite staff credentials)**: If `onsite_service` is **true**.  
   - **Check B (Account ownership)**: If `data_access` is **anonymous** or **personal**.  
   - **Check C (Direct settlement documents)**: If `settlement_channel` is **direct** (not applicable here).  
   - **Check A (Entity identity)**: No clear attribute-based rule; skip unless material evidence suggests applicability.  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)` to retrieve findings and `evidence_id`.  
   - Record findings (e.g., `platform_authorization_invalid`, `data_terms_missing`, `onsite_qualification_invalid`).  

3. **Submit report**:  
   - If **any** applicable finding is defective (e.g., `platform_authorization_invalid`), use `decision: request_changes`.  
   - If **all** applicable findings are consistent, use `decision: approve`.  

## Cautions  
- Do not assume checks are required based on check names alone; use attribute-based logic.  
- Ensure all applicable checks are inspected even if a defect is found.  
- Use the exact `check_id` and `finding` enums provided in the tool definitions.  

Current observations and environment feedback always override this skill.