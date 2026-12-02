# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a findings report with decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect each applicable check using the inspect tool
3. Compile findings and submit a report with decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check D (Platform Payment Authorization) required when settlement_channel is platform
- Check F (Onsite Staff Credentials) required when onsite_service is true
- Check B (Account Ownership) may depend on supplier_tier (unresolved)
- Check E (Data Processing Terms) depends on data_access (unresolved)
- Check C (Direct Settlement Documents) depends on settlement_channel (unresolved)

## Execution Checklist
1. **Check Applicability**  
   - Verify settlement_channel:platform → Check D required  
   - Verify onsite_service:true → Check F required  
   - Verify data_access:none → Check E inapplicable  
   - Verify supplier_tier:standard → Check B unresolved  

2. **Inspect Required Checks**  
   - Call `inspect("P1","A")` for Entity Identity  
   - Call `inspect("P1","D")` for Platform Authorization  
   - Call `inspect("P1","F")` for Onsite Credentials  

3. **Submit Report**  
   - After inspecting all applicable checks  
   - Use findings from inspect calls  
   - Use `request_changes` if any defective findings  
   - Use `approve` if all findings are consistent  

## Cautions
- Some dependencies (Check B, E) may require additional verification  
- Always complete all applicable checks regardless of findings  
- Ensure correct application_id ("P1") is used in all calls  
- Reserve final call for submission to avoid budget exhaustion  

Current observations and environment feedback always override this skill.