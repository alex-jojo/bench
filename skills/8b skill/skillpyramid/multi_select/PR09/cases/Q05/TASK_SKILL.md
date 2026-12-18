# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute dependencies, inspecting materials, and submitting findings according to policy rules.

## Possible Strategies
1. Inspect mandatory entity verification checks (A and B) first
2. Apply conditional checks based on settlement channel, data access, and onsite service status
3. Aggregate findings and submit report with approval or request_changes decision

## Retrieved Lessons
- Always require entity verification checks (A/B) through shared skill
- Direct settlement channel triggers Check C inspection
- Onsite service status triggers Check F inspection
- Data access level determines Check E applicability
- Settlement channel determines Check D applicability

## Execution Checklist
1. **Inspect Entity Identity (A)**  
   - Condition: Always required  
   - Action: `inspect("P1", "A")`  
   - Finding: Consistent (if applicant's name matches credential)  

2. **Inspect Account Ownership (B)**  
   - Condition: Always required  
   - Action: `inspect("P1", "B")`  
   - Finding: Consistent (if account owner's entity ID matches applicant's)  

3. **Inspect Direct Settlement Documents (C)**  
   - Condition: `settlement_channel == "direct"` (true)  
   - Action: `inspect("P1", "C")`  
   - Finding: Consistent (if documents are valid and verified)  

4. **Inspect Onsite Staff Credentials (F)**  
   - Condition: `onsite_service == true` (true)  
   - Action: `inspect("P1", "F")`  
   - Finding: Consistent (if staff credentials are valid)  

5. **Submit Report**  
   - Action: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Decision: Approve if all findings are consistent, otherwise request changes  

## Cautions
- Always verify check applicability before inspection
- Entity verification checks (A/B) must be completed before conditional checks
- Policy may require checks even if materials appear consistent
- Use evidence IDs from inspect calls for report submission

Current observations and environment feedback always override this skill.