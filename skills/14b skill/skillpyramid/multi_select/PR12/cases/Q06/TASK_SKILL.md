# Supplier Application Check Applicability Rules  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) are applicable to the current supplier application based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. **Attribute Mapping**: Use the five public attributes to determine check applicability based on known rules (e.g., Check D applies when settlement_channel is platform).  
2. **Conditional Inspection**: Execute `inspect(application_id, check_id)` only for checks whose conditions match the current attributes.  
3. **Report Compilation**: Include findings from applicable checks in the report. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**: Each check is a Boolean function of up to two attributes. For example, Check D applies when `settlement_channel == "platform"`.  
- **multi-select-pr12-r09**: Check D is required for platform settlement channels; Check E is required for non-"none" data access.  
- **multi-select-pr12-r14**: Check A/B may depend on unconfirmed attributes (e.g., supplier tier), but Check D/E/F have clearer conditions.  
- **multi-select-pr12-r19**: Only inspect checks explicitly tied to the current application’s attributes (e.g., Check D for platform).  

## Execution Checklist  
1. **Evaluate Applicability**:  
   - **Check D (Platform payment authorization)**: Applicable because `settlement_channel == "platform"`.  
   - All other checks (A, B, C, E, F) are **not applicable** based on current attributes:  
     - `data_access == "none"` (excludes Check E).  
     - `onsite_service == false` (excludes Check F).  
     - No evidence ties A/B/C to current attributes (e.g., tier=standard, region=domestic).  

2. **Execute Inspections**:  
   - Call `inspect("P1", "D")` to verify platform payment authorization.  

3. **Submit Report**:  
   - Include only Check D in the report.  
   - Use `decision: "approve"` if finding is `consistent`; otherwise, `request_changes`.  

## Cautions  
- **Avoid Unproven Assumptions**: Do not inspect checks (e.g., A/B/C) without explicit attribute conditions (e.g., tier=premium, region=overseas).  
- **Budget Constraints**: Limit calls to 12 total (inspect once for D, submit once).  
- **Report Accuracy**: Only include findings from applicable checks (e.g., Check D).  

Current observations and environment feedback always override this skill.