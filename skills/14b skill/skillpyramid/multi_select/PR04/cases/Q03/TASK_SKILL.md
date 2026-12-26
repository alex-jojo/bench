# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating checks (A-F) against attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting a structured report.  

## Possible Strategies  
1. Map each check to its governing attributes using policy rules  
2. Execute inspections for applicable checks using the inspect tool  
3. Aggregate findings and evidence from inspections  
4. Submit report with decision based on findings  

## Retrieved Lessons  
- **multi-select-pr04-r20**: Attribute-to-check mapping requires strict adherence to policy rules rather than intuitive assumptions.  
- **multi-select-pr04-r18**: Reports must include all applicable checks with their specific findings and evidence IDs.  
- **multi-select-pr04-r11**: Platform-specific checks (D) require special attention when settlement_channel is platform.  

## Execution Checklist  
1. **Identify applicable checks based on attributes**:  
   - **Check A (Entity identity)**: Always required (no clear attribute dependency, but applied in R20).  
   - **Check B (Account ownership)**: Required if `supplier_tier == "premium"` (observed in R20).  
   - **Check D (Platform payment authorization)**: Required if `settlement_channel == "platform"`.  
   - **Check E (Data processing terms)**: Required if `data_access == "personal"`.  
   - **Check F (Onsite staff credentials)**: Required if `onsite_service == true`.  
   - **Check C (Direct settlement documents)**: Not applicable (`settlement_channel == "platform"`).  

2. **For each applicable check**:  
   a. Call `inspect(application_id, check_id)`.  
   b. Record `finding` and `evidence_id` from the response.  

3. **Compile findings into report**:  
   - Include all applicable checks with their findings and evidence.  
   - Use `request_changes` if any finding is defective (e.g., `data_terms_missing`, `onsite_qualification_invalid`).  
   - Use `approve` if all findings are consistent.  

4. **Submit report using `submit_report` with all required parameters**.  

## Cautions  
- Never assume check applicability based on check names; strictly follow attribute-based logic.  
- Ensure all inspections are completed within 12 calls.  
- Always use evidence IDs from the current episode’s inspections.  
- Complete all applicable checks even if defects are found.  

Current observations and environment feedback always override this skill.