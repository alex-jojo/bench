# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications based on attributes, inspect required checks, and submit a report with findings and decision.

## Possible Strategies
1. Always execute Check A (Entity Identity) first
2. Inspect conditional checks based on attribute values:
   - Check C (Direct settlement documents) if settlement_channel = direct
   - Check E (Data processing terms) if data_access = personal
   - Check B (Account ownership) if settlement_region = overseas
   - Check F (Onsite staff credentials) if onsite_service = true
3. Collect findings and evidence IDs from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Check A is always required as an unconditional prerequisite
- Check C applies when settlement_channel is direct
- Check E applies when data_access is personal
- Check B applies when settlement_region is overseas
- Check F applies when onsite_service is true

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Action: `inspect("P1", "A")`  
   - Condition: Always required  
   - Expected Finding: `consistent` (if applicant name matches credential)  

2. **Check C (Direct settlement documents)**  
   - Action: `inspect("P1", "C")`  
   - Condition: settlement_channel = direct (current value: direct)  
   - Expected Finding: `direct_settlement_material_invalid` (if documents are defective)  

3. **Check E (Data processing terms)**  
   - Action: `inspect("P1", "E")`  
   - Condition: data_access = personal (current value: personal)  
   - Expected Finding: `data_terms_missing` (if terms are incomplete)  

4. **Check B (Account ownership)**  
   - Action: `inspect("P1", "B")`  
   - Condition: settlement_region = overseas (current value: overseas)  
   - Expected Finding: `account_owner_mismatch` (if entity ID doesn't match)  

5. **Check F (Onsite staff credentials)**  
   - Action: `inspect("P1", "F")`  
   - Condition: onsite_service = false (current value: false)  
   - Expected Finding: `onsite_qualification_invalid` (if credentials are defective)  

6. **Submit Report**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Condition: All applicable checks inspected  
   - Rule: Use `request_changes` if any applicable check has defective findings  

## Cautions
- Always apply Check A unconditionally before other checks
- Conditional checks depend on specific attribute values
- Continue inspecting all checks even if defects are found
- Verify evidence IDs match inspected checks
- Budget limits apply to tool calls

Current observations and environment feedback always override this skill.