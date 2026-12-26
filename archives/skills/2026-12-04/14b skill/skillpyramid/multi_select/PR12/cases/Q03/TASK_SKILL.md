# Supplier Application Check Applicability Rules  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which checks (A-F) apply to a supplier application based on the settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes using conditional rules.  

## Possible Strategies  
1. **Attribute-Based Check Selection**:  
   - **Check D** (Platform payment authorization) applies when `settlement_channel == "platform"`.  
   - **Check E** (Data processing terms) applies when `data_access == "personal"`.  
   - **Check F** (Onsite staff credentials) applies when `onsite_service == true`.  
   - **Check B** (Account ownership) and **Check A** (Entity identity) are provisionally tied to `supplier_tier == "premium"` (based on multi-select-pr12-r09).  
   - **Check C** (Direct settlement documents) is inapplicable when `settlement_channel == "platform"`.  

2. **Execution**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect `finding` and `evidence_id` from each inspection.  

3. **Report Compilation**:  
   - Include all applicable checks in the report.  
   - Use `decision: approve` if all findings are consistent; `request_changes` if any defective findings (e.g., `subject_identity_mismatch`, `data_terms_missing`) are found.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**: Provides foundational logic for attribute-based check selection.  
- **multi-select-pr12-r09**: Confirms Check D applies for `platform` channels and Check E for `personal` data access.  
- **multi-select-pr12-r04**: Indicates Check F applies for `onsite_service == true`.  
- **multi-select-pr12-r14**: Highlights that Check A/B may be required for `premium` tiers.  

## Execution Checklist  
1. **Identify Applicable Checks**:  
   - **Check D**: `settlement_channel == "platform"` → **Required**.  
   - **Check E**: `data_access == "personal"` → **Required**.  
   - **Check F**: `onsite_service == true` → **Required**.  
   - **Check B**: `supplier_tier == "premium"` → **Tentatively Required** (inspect to confirm).  
   - **Check A**: `supplier_tier == "premium"` → **Tentatively Required** (inspect to confirm).  
   - **Check C**: `settlement_channel == "platform"` → **Inapplicable**.  

2. **Perform Inspections**:  
   - Call `inspect("P1", "D")`, `inspect("P1", "E")`, `inspect("P1", "F")`, `inspect("P1", "B")`, and `inspect("P1", "A")`.  

3. **Submit Report**:  
   - Include findings and evidence IDs for all inspected checks.  
   - Use `decision: approve` if all findings are `consistent`; otherwise, `request_changes`.  

## Cautions  
- **Budget Constraint**: Use at most 12 calls (e.g., 5 inspections + 1 submission).  
- **Unresolved Dependencies**: Check A/B may not always apply for `premium` tiers; inspect regardless.  
- **Material Validity**: Do not assume findings are consistent; always inspect.  
- **Report Accuracy**: Include only applicable checks once each with correct evidence IDs.  

Current observations and environment feedback always override this skill.