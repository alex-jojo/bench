# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by identifying mandatory and conditional checks, inspecting all applicable checks, and submitting a report with a decision based on findings.

## Possible Strategies
1. Perform mandatory checks A (entity identity) and B (account ownership) first
2. Evaluate conditional checks based on application attributes:
   - Check C if settlement_channel is direct
   - Check D if settlement_channel is platform
   - Check E if data_access is personal
   - Check F if onsite_service is true
3. Compile findings from all applicable checks
4. Submit report with approval or change request decision

## Retrieved Lessons
- Always require checks A and B regardless of other attributes
- Conditional checks (C-F) depend on specific attribute combinations
- Defective findings in conditional checks require request_changes but do not invalidate mandatory checks
- Policy rules override intuitive expectations about check requirements

## Execution Checklist
1. **Mandatory Checks**  
   - Inspect A: Entity identity (applicant's name vs credential)  
   - Inspect B: Account ownership (entity ID match)  
   *Use `inspect(application_id, "A")` and `inspect(application_id, "B")`*

2. **Conditional Checks**  
   - **Check C (Direct Settlement Documents)**: Required since settlement_channel is direct  
     *Use `inspect(application_id, "C")`*  
   - **Check E (Data Processing Terms)**: Required since data_access is personal  
     *Use `inspect(application_id, "E")`*  
   - **Check F (Onsite Staff Credentials)**: Required since onsite_service is true  
     *Use `inspect(application_id, "F")`*  

3. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs  
   - Use `approve` if all findings are consistent  
   - Use `request_changes` if any check has a defective finding  
   *Use `submit_report(application_id, report)` with compiled findings*

## Cautions
- Policy rules may require checks even if attributes suggest otherwise
- Attribute dependencies can vary between applications
- Always verify check applicability before inspection
- Maintain inspection order independence as checks are independent
- Defective material in conditional checks requires request_changes but does not invalidate mandatory checks

Current observations and environment feedback always override this skill.