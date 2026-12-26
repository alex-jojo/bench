# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting compliant reports with findings and evidence.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or change request decision

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check A (Entity Identity) is always required
  - Check D (Platform Payment Authorization) applies when settlement_channel is platform
  - Check E (Data Processing Terms) applies when data_access is personal
  - Check F (Onsite Staff Credentials) applies when onsite_service is true
  - Check C (Direct Settlement Documents) applies when settlement_channel is direct
  - Check B (Account Ownership) depends on entity ID matches (not applicable in this case)

## Execution Checklist
1. **Inspect Check A**  
   - Call: `inspect("P1", "A")`  
   - Verify applicant name matches credential  

2. **Inspect Check D**  
   - Call: `inspect("P1", "D")`  
   - Validate platform payment authorization  

3. **Inspect Check E**  
   - Call: `inspect("P1", "E")`  
   - Confirm data processing terms are present  

4. **Submit Report**  
   - Call: `submit_report("P1", {checks: [A, D, E findings], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from inspections  

## Cautions
- Always inspect all applicable checks even if defects are found
- Defective findings require `request_changes` but inspections must continue
- Current attributes (platform channel, personal data access) trigger specific checks
- Ensure all findings match attribute conditions before submission

Current observations and environment feedback always override this skill.