# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on attributes like settlement_channel, data_access, and onsite_service. Submit findings and evidence IDs for all applicable checks.

## Possible Strategies
1. Inspect mandatory checks A (Entity identity) and B (Account ownership) first
2. Evaluate conditional checks based on attribute values:
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check F (Onsite staff credentials) if onsite_service is true
3. Submit report with findings and decision

## Retrieved Lessons
- Always inspect checks A and B for entity identity and account ownership verification
- Check C applies to direct settlement channels
- Check F applies to onsite services
- Data access level (none/anonymous/personal) determines Check E applicability
- Supplier tier (standard/premium) affects Check F requirements

## Execution Checklist
1. **Inspect Check A** (Entity identity):  
   - Use `inspect("P1", "A")` to compare applicant's name with credential  
   - Material handle: M1  

2. **Inspect Check B** (Account ownership):  
   - Use `inspect("P1", "B")` to verify entity ID match  
   - Material handle: M2  

3. **Inspect Check C** (Direct settlement documents):  
   - Required because settlement_channel is direct  
   - Use `inspect("P1", "C")` to verify document number and validity  
   - Material handle: M3  

4. **Inspect Check F** (Onsite staff credentials):  
   - Required because onsite_service is true  
   - Use `inspect("P1", "F")` to validate staff credentials  
   - Material handle: M6  

5. **Submit Report**:  
   - Include findings for all applicable checks (A, B, C, F)  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  

## Cautions
- Defective findings in conditional checks (C/F) require `request_changes` but do not invalidate mandatory checks (A/B)
- Limited tool_call_budget requires efficient check selection
- Always verify attribute dependencies before inspecting conditional checks

Current observations and environment feedback always override this skill.