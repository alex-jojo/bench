# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting findings with a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect each applicable check to obtain findings and evidence IDs
3. Compile findings into a report with decision (approve/request_changes)

## Retrieved Lessons
- Use attribute-based check applicability from supplier-application-review-rules
- Delegate settlement-channel checks to shared skill for C/D applicability
- Apply check F when onsite_service is true
- Apply check C when settlement_channel is direct
- Check E only applies to personal data access

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check C (Direct settlement documents) applies because settlement_channel is "direct"  
   - Check F (Onsite staff credentials) applies because onsite_service is true  
   - Check E (Data processing terms) does not apply because data_access is "none"  
   - Check A/B (Entity identity/Account ownership) do not apply for "standard" tier  

2. **Inspect Applicable Checks**  
   - Call `inspect("P1", "C")` to verify direct settlement documents (material handle M3)  
   - Call `inspect("P1", "F")` to verify onsite staff credentials (material handle M6)  

3. **Submit Report**  
   - After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - Use "request_changes" if any check has defective findings  

## Cautions
- Assumes attribute-based check applicability; requires accurate material inspection results  
- No cross-check validation for standard tier rules  
- Ensure all applicable checks are inspected before submission  
- Budget constraints may limit the number of inspections  

Current observations and environment feedback always override this skill.