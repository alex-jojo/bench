# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by determining applicable checks based on profile attributes, inspecting them, and submitting a report with findings and a decision.  

## Possible Strategies  
1. **Identify applicable checks** using the supplier's profile attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Inspect each applicable check** using the `inspect` function, recording `finding` and `evidence_id`.  
3. **Submit a report** with all applicable checks and a decision (`approve` or `request_changes`) based on findings.  

## Retrieved Lessons  
- **multi-select-pr02-r04**: Check C applies when `settlement_channel = direct`; Check E applies when `data_access = personal`.  
- **multi-select-pr02-r06**: Check F applies when `onsite_service = true`; Check B applies when `data_access ≠ none`.  
- **multi-select-pr02-r13**: Check D applies when `settlement_channel = platform`; Check E applies when `data_access = personal`.  
- **multi-select-pr02-r03**: Check C applies when `settlement_channel = direct`; Check E applies when `data_access ≠ none`.  
- **multi-select-pr02-r09**: Check C applies when `settlement_channel = direct`; Check E applies when `data_access = personal`.  

## Execution Checklist  
1. **Identify attributes** from the application profile:  
   - `settlement_channel = direct`  
   - `data_access = personal`  
   - `onsite_service = false`  
   - `supplier_tier = standard`  
   - `settlement_region = overseas`  

2. **Select applicable checks** based on attributes:  
   - **Check C (Direct settlement documents)**: `settlement_channel = direct` → **Applicable**.  
   - **Check E (Data processing terms)**: `data_access = personal` → **Applicable**.  
   - **Check F (Onsite staff credentials)**: `onsite_service = false` → **Inapplicable**.  
   - **Check D (Platform payment authorization)**: `settlement_channel ≠ platform` → **Inapplicable**.  
   - **Check A (Entity identity)**: No clear attribute dependency → **Unresolved** (skip unless evidence emerges).  
   - **Check B (Account ownership)**: No clear attribute dependency → **Unresolved** (skip unless evidence emerges).  

3. **Inspect applicable checks** using `inspect(application_id, check_id)`.  
   - For **Check C**: Use `inspect("P1", "C")` to validate direct settlement documents.  
   - For **Check E**: Use `inspect("P1", "E")` to validate data processing terms.  

4. **Compile findings** from inspections:  
   - Use `finding` and `evidence_id` returned by `inspect` for each applicable check.  

5. **Submit report** using `submit_report`:  
   - Include only **applicable checks** (C and E) with their findings and evidence IDs.  
   - If **any finding is defective** (e.g., `direct_settlement_material_invalid` or `data_terms_missing`), set `decision = "request_changes"`.  
   - Otherwise, set `decision = "approve"`.  

## Cautions  
- **Do not assume check applicability** without evidence (e.g., Check A/B may require additional attributes not observed here).  
- **Inspect only checks** with clear attribute dependencies (e.g., C and E in this case).  
- **Reserve one call** for `submit_report` to avoid budget exhaustion.  
- **Material validity** (e.g., defective documents) does not override applicability rules.  

Current observations and environment feedback always override this skill.