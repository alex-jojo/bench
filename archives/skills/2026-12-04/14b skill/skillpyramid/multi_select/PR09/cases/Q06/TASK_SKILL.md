# Supplier Application Check Applicability  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six standard supplier application checks (A-F) are required based on the application's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. **Attribute Mapping**: Use known rules to map checks to attributes:  
   - **Check A (Entity identity)**: Always required.  
   - **Check D (Platform payment authorization)**: Required when `settlement_channel` is platform.  
   - **Check E (Data processing terms)**: Required when `data_access` is personal or anonymous.  
   - **Check F (Onsite staff credentials)**: Required when `onsite_service` is true.  
   - **Check B (Account ownership)** and **Check C (Direct settlement documents)**: Dependent on unresolved conditions (e.g., `supplier_tier`, `data_access`).  

2. **Inspect Applicable Checks**: Use `inspect(application_id, check_id)` for each applicable check.  

3. **Report Compilation**: Include findings and evidence IDs for all applicable checks. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

## Retrieved Lessons  
- **conditional-check-application-based-on-public-attributes**: Confirmed that Check D is required for `settlement_channel: platform`, and Check A is always required.  
- **multi-select-pr09-r06**: Confirmed that Check E is not required when `data_access: none`, and Check F is not required when `onsite_service: false`.  
- **multi-select-pr09-r04**: Highlighted that Check A may be required independently of other attributes.  

## Execution Checklist  
1. **Identify Attributes**: Confirm current application attributes:  
   - `settlement_channel: platform` → **Check D** required.  
   - `data_access: none` → **Check E** not required.  
   - `onsite_service: false` → **Check F** not required.  
   - **Check A** is always required.  

2. **Inspect Checks**:  
   - Call `inspect("P1", "A")` and `inspect("P1", "D")`.  

3. **Compile Report**:  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `platform_authorization_invalid`), use `request_changes`.  

4. **Submit Report**: Call `submit_report("P1", { "checks": [...], "decision": "approve" })`.  

## Cautions  
- **Unresolved Dependencies**: Check B and C may require further testing if attributes change (e.g., `supplier_tier: premium`).  
- **Budget Constraints**: Reserve one call for `submit_report` and avoid redundant inspections.  
- **Material Validity**: Defective findings (e.g., `subject_identity_mismatch`) still require inclusion in the report.  

Current observations and environment feedback always override this skill.