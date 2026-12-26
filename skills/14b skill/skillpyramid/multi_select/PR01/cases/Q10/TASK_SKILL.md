# Supplier Review Check Applicability  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier-application-review: Determine which checks (A-F) are conditionally required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), inspect them, and submit a report.  

## Possible Strategies  
Use public attributes to determine applicable checks:  
- **Check A (Entity identity)**: Required if `data_access` is **personal**.  
- **Check C (Direct settlement documents)**: Required if `settlement_channel` is **direct**.  
- **Check E (Data processing terms)**: Required if `data_access` is **personal**.  
- **Check F (Onsite staff credentials)**: Required if `onsite_service` is **true**.  

Other checks (B, D) are not required for this profile (`supplier_tier` is standard, `settlement_channel` is direct).  

## Retrieved Lessons  
- **supplier-review-check-applicability-policy**: Checks are conditionally required based on up to two attributes.  
- **multi-select-pr01-r09**: Confirmed `settlement_channel` determines C/D, `data_access` determines E, and `onsite_service` determines F.  
- **multi-select-pr01-r17**: Confirmed `data_access: personal` triggers E, `onsite_service: true` triggers F.  
- **multi-select-pr01-r02**: Confirmed `settlement_channel: direct` triggers C, `data_access: personal` triggers E.  

## Execution Checklist  
1. **Inspect Check A**:  
   - **Condition**: `data_access` is **personal** (true).  
   - Use `inspect("P1", "A")`.  

2. **Inspect Check C**:  
   - **Condition**: `settlement_channel` is **direct** (true).  
   - Use `inspect("P1", "C")`.  

3. **Inspect Check E**:  
   - **Condition**: `data_access` is **personal** (true).  
   - Use `inspect("P1", "E")`.  

4. **Inspect Check F**:  
   - **Condition**: `onsite_service` is **true** (true).  
   - Use `inspect("P1", "F")`.  

5. **Compile Report**:  
   - Include findings and evidence IDs from A, C, E, F.  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`, etc.), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  

6. **Submit Report**:  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.  

## Cautions  
- Do not assume checks apply based on names (e.g., Check B is not required for `supplier_tier: standard`).  
- Always validate applicability using the `inspect` tool, even if conditions seem clear.  
- Reserve one call for final submission to avoid budget exhaustion.  

Current observations and environment feedback always override this skill.