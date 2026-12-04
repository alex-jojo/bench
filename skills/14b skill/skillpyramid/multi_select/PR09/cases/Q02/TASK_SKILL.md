# Supplier Application Check Applicability  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate which of the six standard supplier application checks (A-F) are required for a given application by analyzing public attributes and applying attribute-specific rules.  

## Possible Strategies  
1. **Attribute Evaluation**: Map checks to their required conditions using public attributes.  
   - **Check A (Entity identity)**: Always required (no attribute dependency).  
   - **Check B (Account ownership)**: Required if `supplier_tier` is premium or `data_access` is personal.  
   - **Check C (Direct settlement documents)**: Required if `settlement_channel` is direct.  
   - **Check D (Platform payment authorization)**: Required if `settlement_channel` is platform.  
   - **Check E (Data processing terms)**: Required if `data_access` is personal or anonymous.  
   - **Check F (Onsite staff credentials)**: Required if `onsite_service` is true.  
2. **Inspect Applicable Checks**: Use `inspect()` for each applicable check.  
3. **Compile Findings**: Use findings and evidence IDs from inspections.  
4. **Submit Report**: Approve if all findings are consistent; otherwise, request changes.  

## Retrieved Lessons  
- **conditional-check-application-based-on-public-attributes**: Framework for determining check applicability based on attributes.  
- **conditional-check-applicability-rules**: Methodology for evaluating check requirements using public attributes.  
- **multi-select-pr09-r06**: Observed that Check A applies when `supplier_tier` is premium, Check B when `settlement_channel` is platform, and Check C when `settlement_channel` is direct.  
- **multi-select-pr09-r04**: Check E is required when `data_access` is anonymous.  

## Execution Checklist  
1. **Evaluate Attributes**:  
   - `settlement_channel` is direct → **Check C** required.  
   - `data_access` is anonymous → **Check E** required.  
   - `supplier_tier` is premium → **Check A** and **Check B** required.  
   - `onsite_service` is false → **Check F** not required.  
2. **Inspect Checks**:  
   - Call `inspect("P1", "A")` for Check A.  
   - Call `inspect("P1", "B")` for Check B.  
   - Call `inspect("P1", "C")` for Check C.  
   - Call `inspect("P1", "E")` for Check E.  
3. **Compile Findings**:  
   - Use returned `finding` and `evidence_id` for each check.  
4. **Submit Report**:  
   - Include only checks A, B, C, E.  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`), use `request_changes`.  

## Cautions  
- **Attribute-Based Rules**: Ensure checks are only included if their conditions are met (e.g., Check B only if `supplier_tier` is premium).  
- **Material Validity**: Defective findings (e.g., `data_terms_missing`) still require inclusion in the report.  
- **Budget Constraints**: Limit to 12 calls; reserve one for `submit_report`.  
- **Unresolved Conditions**: Do not assume rules not explicitly validated (e.g., Check B’s dependency on `data_access`).  

Current observations and environment feedback always override this skill.