# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier applications by conditionally inspecting checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.  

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
- **supplier-application-review-process**: High-level pattern for conditional review based on public attributes.  
- **multi-select-pr10-r10**: Provisional skill for review with focus on data access, settlement channel, and tier.  
- **multi-select-pr10-r16**: Rules for Check C (direct settlement) when `settlement_channel == "direct"`, Check E (data terms) when `data_access == "personal"`, and Check F (onsite) when `onsite_service == true`.  
- **multi-select-pr10-r02**: Check B (account ownership) applies only if `supplier_tier == "premium"` (not applicable here).  

## Execution Checklist  
1. **Identify Applicable Checks**:  
   - **Check C**: Required if `settlement_channel == "direct"` (current: direct → inspect).  
   - **Check E**: Required if `data_access == "personal"` (current: personal → inspect).  
   - **Check A**: Unresolved dependency, but inspect as part of standard review.  
   - **Check B**: Not required for `supplier_tier == "standard"` (current: standard → skip).  
   - **Check D**: Not required for `settlement_channel == "direct"` (current: direct → skip).  
   - **Check F**: Not required for `onsite_service == false` (current: false → skip).  

2. **Inspect Checks**:  
   - Call `inspect("P1", "C")` for direct settlement documents.  
   - Call `inspect("P1", "E")` for data processing terms.  
   - Call `inspect("P1", "A")` for entity identity (tentative).  

3. **Compile Report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any check has a defective finding (e.g., `direct_settlement_material_invalid`, `data_terms_missing`).  

4. **Submit Report**:  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" or "request_changes" })`.  

## Cautions  
- **Check A**: Rule dependency is unresolved; inspect but treat findings cautiously.  
- **Check B**: Only required for premium tiers (not applicable here).  
- **Check C/E**: Ensure material validity (e.g., document numbers, terms presence).  
- **Tool Budget**: Limit to 12 calls; reserve one for `submit_report`.  
- **Defective Material**: Include in report but trigger `request_changes`.  

Current observations and environment feedback always override this skill.