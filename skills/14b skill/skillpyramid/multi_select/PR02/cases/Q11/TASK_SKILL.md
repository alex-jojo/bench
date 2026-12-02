# Supplier Check Applicability Review  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by determining applicable checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting findings.  

## Possible Strategies  
1. Map each check (A-F) to the supplier's public attributes using predefined rules (e.g., Check C applies when `settlement_channel` is `direct`).  
2. Use the policy that each check depends on at most two attributes.  
3. Inspect applicable checks using the `inspect` tool.  
4. Submit findings with `submit_report` after evaluating all applicable checks.  

## Retrieved Lessons  
- **supplier-review-check-applicability**: Checks are determined by public attributes (e.g., `settlement_channel` triggers Check C).  
- **multi-select-pr02-r03**: `data_access: anonymous` and `settlement_channel: direct` are key attributes for determining check applicability.  
- **multi-select-pr02-r04**: `data_access: anonymous` triggers Check E, and `settlement_channel: direct` triggers Check C.  

## Execution Checklist  
1. **Identify applicable checks**:  
   - **Check C (Direct settlement documents)** applies when `settlement_channel` is `direct` (current value: `direct`).  
   - **Check E (Data processing terms)** applies when `data_access` is `anonymous` (current value: `anonymous`).  
   - **Other checks (A, B, D, F)** are not applicable based on current attributes:  
     - Check A/B: No clear attribute dependency (supplier_tier is `standard`, not `premium`).  
     - Check D: `settlement_channel` is `direct`, not `platform`.  
     - Check F: `onsite_service` is `false`.  

2. **Inspect checks**:  
   - Call `inspect("P1", "C")` for Direct settlement documents.  
   - Call `inspect("P1", "E")` for Data processing terms.  

3. **Compile findings**:  
   - Use the returned `finding` and `evidence_id` from each inspection.  

4. **Submit report**:  
   - If all findings are `consistent`, use `approve`.  
   - If any finding is defective (e.g., `direct_settlement_material_invalid` or `data_terms_missing`), use `request_changes`.  

## Cautions  
- Do not assume checks apply if their conditions are not explicitly met by the public attributes.  
- Ensure all applicable checks are inspected even if a defect is found.  
- Strictly adhere to the 12-call budget limit, reserving one call for `submit_report`.  
- Use only the `inspect` and `submit_report` tools as defined in the action space.  

Current observations and environment feedback always override this skill.