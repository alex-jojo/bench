# Supplier Application Check Mapping  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which checks (A-F) are applicable for the current supplier application based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. **Identify Public Attributes**: Extract the five public attributes from the application.  
2. **Map Attributes to Checks**: Use attribute values to determine which checks are applicable based on inferred rules (e.g., `onsite_service = true` → Check F).  
3. **Conditional Inspection**: For each applicable check, call `inspect(application_id, check_id)` and record findings and evidence IDs.  
4. **Compile Findings**: Aggregate all applicable checks with their findings and evidence IDs.  
5. **Submit Report**: Use `submit_report` with:  
   - All applicable checks (with findings and evidence IDs).  
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

## Retrieved Lessons  
- **supplier-application-review-abstract**: Checks are conditionally applied based on public attributes (e.g., `data_access = personal` → Check E).  
- **multi-select-pr09-r02**: Check A applies when `supplier_tier = premium`; Check F applies when `onsite_service = true`.  
- **multi-select-pr09-r12**: Check A applies when `data_access ≠ none` (conflict with r02; resolved by prioritizing `supplier_tier` for Check A).  

## Execution Checklist  
1. **Identify Attributes**:  
   - `settlement_region`: overseas  
   - `settlement_channel`: direct  
   - `data_access`: none  
   - `onsite_service`: true  
   - `supplier_tier`: premium  

2. **Determine Applicable Checks**:  
   - **Check A (Entity identity)**: Applicable if `supplier_tier = premium` (from r02).  
   - **Check F (Onsite staff credentials)**: Applicable if `onsite_service = true` (from r05).  
   - **Other Checks**:  
     - Check B: Not applicable (requires `data_access = personal`).  
     - Check C: Not applicable (requires `settlement_region = domestic`).  
     - Check D: Not applicable (requires `settlement_channel = platform`).  
     - Check E: Not applicable (requires `data_access = personal`).  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "A")` and `inspect("P1", "F")`.  

4. **Submit Report**:  
   - Include findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `subject_identity_mismatch`), set decision to `request_changes`.  

## Cautions  
- **Conflicting Rules**: Check A’s applicability depends on both `supplier_tier` (r02) and `data_access` (r12). Prioritize `supplier_tier` here.  
- **Unresolved Cases**: Rules for Check B and Check A may require further validation.  
- **No Assumptions**: Do not infer check applicability from check names (e.g., "platform" in Check D does not imply applicability).  

Current observations and environment feedback always override this skill.