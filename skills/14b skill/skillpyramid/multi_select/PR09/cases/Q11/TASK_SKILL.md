# Supplier Application Review Logic  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by conditionally applying checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting a structured report.  

## Possible Strategies  
1. **Attribute Mapping**: Use observed rules from historical trajectories to determine check applicability.  
2. **Conditional Inspection**: Inspect only checks that match attribute-based rules (e.g., Check C applies if `settlement_channel` is `direct`).  
3. **Report Compilation**: Aggregate findings from inspections and decide `approve` or `request_changes` based on defects.  

## Retrieved Lessons  
- **supplier-application-review-abstract**: Checks are conditionally applied based on attributes (e.g., `data_access`, `settlement_channel`).  
- **multi-select-pr09-r19**: Check A/B apply when `data_access` is `anonymous`; Check C applies when `settlement_channel` is `direct`.  
- **multi-select-pr09-r12**: Check C may be inapplicable for `direct` + `personal` data access (but not tested here).  

## Execution Checklist  
1. **Identify Application Attributes**:  
   - `settlement_region`: overseas  
   - `settlement_channel`: direct  
   - `data_access`: anonymous  
   - `onsite_service`: false  
   - `supplier_tier`: standard  

2. **Determine Applicable Checks**:  
   - **Check A**: `data_access` is `anonymous` → **Applicable** (r19).  
   - **Check B**: `data_access` is `anonymous` → **Applicable** (r19).  
   - **Check C**: `settlement_channel` is `direct` → **Applicable** (r19).  
   - **Check D**: `settlement_channel` is `direct` → **Inapplicable** (r19).  
   - **Check E**: `data_access` is `anonymous` → **Inapplicable** (r19).  
   - **Check F**: `onsite_service` is `false` → **Inapplicable** (r19).  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, and `inspect("P1", "C")`.  
   - Record `finding` and `evidence_id` for each.  

4. **Compile Report**:  
   - Include all applicable checks (A, B, C) with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`).  
   - Use `approve` if all findings are `consistent`.  

## Cautions  
- **Do not assume** check applicability based on check names (e.g., "platform" in Check D does not imply applicability for `settlement_channel` = `direct`).  
- **Always validate** with `inspect` even if rules suggest applicability.  
- **Respect the 12-call budget**: Reserve one call for `submit_report`.  

Current observations and environment feedback always override this skill.