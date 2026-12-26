# Supplier Application Review Checker  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier applications by conditionally inspecting checks (A-F) based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.  

## Possible Strategies  
1. **Extract Public Attributes**: Identify the supplier's attributes from the application.  
2. **Determine Applicable Checks**: Use attribute-based rules to select checks (e.g., inspect Check C if `settlement_channel == "direct"`).  
3. **Inspect Checks**: For each applicable check, call `inspect(application_id, check_id)` to gather findings and evidence.  
4. **Compile Findings**: Aggregate results from all applicable checks, including findings and evidence IDs.  
5. **Make Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any defective finding is detected.  
6. **Submit Report**: Use `submit_report(application_id, report)` with findings and decision.  

## Retrieved Lessons  
- **supplier-application-review-process**: Provides high-level pattern for conditional review based on public attributes.  
- **multi-select-pr10-r02**: Confirms Check F is required when `onsite_service: true` and Check B is required only for `supplier_tier: premium`.  
- **multi-select-pr10-r16**: Indicates Check A applies only when `data_access ≠ none`, and Check C applies only when `settlement_channel: platform`.  

## Execution Checklist  
1. **Identify Attributes**:  
   - `settlement_region: domestic`  
   - `settlement_channel: direct`  
   - `data_access: none`  
   - `onsite_service: true`  
   - `supplier_tier: standard`  

2. **Apply Rules**:  
   - **Check A**: Not applicable (`data_access: none`).  
   - **Check B**: Not applicable (`supplier_tier: standard`).  
   - **Check C**: Not applicable (`settlement_channel: direct`).  
   - **Check D**: Not applicable (`settlement_channel: direct`).  
   - **Check E**: Not applicable (`data_access: none`).  
   - **Check F**: Applicable (`onsite_service: true`).  

3. **Inspect Applicable Check (F)**:  
   - Call `inspect("P1", "F")` to verify onsite staff credentials.  
   - Use returned `finding` and `evidence_id` for the report.  

4. **Compile Report**:  
   - Include only Check F with its finding and evidence.  
   - Use `approve` if findings are consistent; `request_changes` if defective.  

5. **Submit Report**:  
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" })` using findings from Check F.  

## Cautions  
- **Attribute Dependency Conflicts**: Check B’s applicability for `supplier_tier: standard` is unresolved; assume not required.  
- **Single Example Limitations**: Rules for Check A and C/D may require further validation.  
- **Tool Budget**: Reserve one call for final submission; avoid redundant inspections.  

Current observations and environment feedback always override this skill.