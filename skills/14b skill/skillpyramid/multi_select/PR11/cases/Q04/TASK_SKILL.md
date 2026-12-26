# Supplier Application Check Eligibility  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier application checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a review report with findings.  

## Possible Strategies  
1. **Attribute Mapping**: Use public attributes to determine which checks are applicable.  
2. **Conditional Inspection**: Inspect only checks that match attribute conditions (e.g., Check C for direct settlement_channel).  
3. **Report Compilation**: Include findings from applicable checks and decide approval based on consistency.  

## Retrieved Lessons  
- **supplier-review-policy-based-on-public-attributes**: Checks depend on specific attribute combinations (e.g., Check E when data_access is personal).  
- **multi-select-pr11-r12**: Check C applies when settlement_channel is direct; Check E applies when data_access is personal.  
- **multi-select-pr11-r15**: Check F is triggered by onsite_service == true, which is false in this case.  

## Execution Checklist  
1. **Identify Applicable Checks**:  
   - **Check C**: settlement_channel == "direct" → **Applicable** (current value: direct).  
   - **Check E**: data_access != "none" → **Applicable** (current value: personal).  
   - **Check A/B**: No confirmed dependency on current attributes (supplier_tier: standard).  
   - **Check D**: settlement_channel == "platform" → **Inapplicable** (current value: direct).  
   - **Check F**: onsite_service == true → **Inapplicable** (current value: false).  

2. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "C")` and `inspect("P1", "E")`.  
   - Use returned `finding` and `evidence_id` for each check.  

3. **Compile Report**:  
   - Include only checks C and E in the report.  
   - If any finding is defective (e.g., `direct_settlement_material_invalid` or `data_terms_missing`), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  

4. **Submit Report**:  
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" })`.  

## Cautions  
- Do not assume checks apply based on names (e.g., Check A/B may not apply to standard-tier suppliers).  
- Inspections consume tool calls; reserve one call for submission.  
- If Check C or E has a defective finding, submit `request_changes` even if other checks are consistent.  

Current observations and environment feedback always override this skill.