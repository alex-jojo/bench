# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting findings with evidence IDs.

## Possible Strategies
1. Use attribute values to determine applicable checks (A-F)
2. Inspect each applicable check using material handles
3. Compile findings and evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Apply check applicability rules from supplier-application-check-applicability-rules
- Always inspect Check A (Entity Identity)
- Use settlement_channel to determine Check C/D applicability
- Use onsite_service to determine Check F applicability
- Use data_access to determine Check E applicability

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check C (Direct Settlement Documents): settlement_channel == "direct"  
   - Check F (Onsite Staff Credentials): onsite_service == true  
   - Check B (Account Ownership): supplier_tier == "premium" (not applicable for standard)  
   - Check D (Platform Authorization): settlement_channel == "platform" (not applicable)  
   - Check E (Data Terms): data_access == "personal" (not applicable for none)  

2. **Inspect Required Checks**  
   - Call `inspect("P1", "A")` for Entity Identity  
   - Call `inspect("P1", "C")` for Direct Settlement Documents  
   - Call `inspect("P1", "F")` for Onsite Staff Credentials  

3. **Compile Findings**  
   - Collect `finding` and `evidence_id` from inspect results  
   - Example: {"check_id": "A", "finding": "consistent", "evidence_id": "M1"}  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve"})`  
   - Use "request_changes" if any finding is defective  

## Cautions
- Ensure correct mapping of attributes to checks
- Handle defective materials by inspecting all applicable checks
- Stay within 12 tool calls (reserve 1 call for submission)
- Check B may require premium tier (not applicable here)
- Do not inspect irrelevant checks to conserve budget

Current observations and environment feedback always override this skill.