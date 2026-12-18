# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings with a decision.

## Possible Strategies
1. Execute mandatory entity identity (Check A) and account ownership (Check B) verification for all applications
2. Inspect conditional checks based on application attributes:
   - Check D (Platform Payment Authorization) when settlement_channel is platform
   - Check E (Data Processing Terms) when data_access is personal
   - Check F (Onsite Staff Credentials) when onsite_service is true
3. Submit report with findings from all inspected checks

## Retrieved Lessons
- Always execute Checks A and B regardless of other attributes
- Check D applies when settlement_channel is platform
- Check E's applicability depends on data_access (personal) or onsite_service (true)
- Check F applies only when onsite_service is true
- Inspect all applicable checks even after defects are found

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Verify applicant's name matches credential  
   - Use `inspect("P1", "A")`  

2. **Inspect Check B (Account Ownership)**  
   - Verify applicant ID matches account owner ID  
   - Use `inspect("P1", "B")`  

3. **Inspect Check D (Platform Payment Authorization)**  
   - Verify authorizing entity and signature record  
   - Use `inspect("P1", "D")` (applicable due to platform settlement channel)  

4. **Submit Report**  
   - Compile findings from A, B, and D  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include evidence IDs from inspections  

## Cautions
- Always execute Checks A and B first  
- Check D is required for platform settlements  
- Data access (none) may affect Check E applicability  
- Onsite service (false) makes Check F inapplicable  
- Defective findings in A/B require request_changes  

Current observations and environment feedback always override this skill.