# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review the supplier application by determining applicable checks (A-F) based on public attributes, inspecting required documentation, and submitting a report with findings and decision.  

## Possible Strategies  
1. **Determine Applicable Checks**: Use attribute-based rules to identify which checks (A-F) apply based on the current profile.  
2. **Inspect Applicable Checks**: Use the `inspect` tool to gather findings and evidence IDs for each applicable check.  
3. **Submit Report**: Compile findings into a report and decide to approve or request changes based on consistency.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**:  
  - **Check A (Entity Identity)**: Always required.  
  - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.  
  - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.  
  - Other checks (B, C, F) are not applicable based on current attributes.  

## Execution Checklist  
1. **Determine Applicable Checks**:  
   - **Check A**: Always applicable.  
   - **Check D**: Applicable (settlement_channel is "platform").  
   - **Check E**: Applicable (data_access is "personal").  
   - **Check B, C, F**: Not applicable.  

2. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "A")` to verify entity identity.  
   - Call `inspect("P1", "D")` to check platform payment authorization.  
   - Call `inspect("P1", "E")` to validate data processing terms.  

3. **Submit Report**:  
   - Use findings from inspections to populate the report.  
   - If all findings are consistent, decide to **approve**.  
   - If any finding is defective, decide to **request_changes**.  

## Cautions  
- Assumes attribute-based check dependencies; ensure accurate attribute values for proper applicability determination.  
- Completes all applicable checks even if defects are found.  
- Uses only commands from the provided `action_space` (inspect and submit_report).  

Current observations and environment feedback always override this skill.