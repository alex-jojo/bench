# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, and submit findings with appropriate decision

## Possible Strategies
1. Identify applicable checks using attribute-based Boolean logic
2. Inspect all applicable checks to gather findings and evidence
3. Submit comprehensive report with findings and decision

## Retrieved Lessons
- Use attribute-based Boolean logic to determine check applicability
- Always inspect checks A (Entity Identity) and C (Direct Settlement Documents) when settlement_channel is direct
- Check B (Account Ownership) applies when supplier_tier is premium
- Data processing terms (E) only apply to personal data_access
- Onsite service (F) only applies when onsite_service is true

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1","A")`  
   - Verify applicant name matches credential  
   - Evidence: M1  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1","B")`  
   - Compare account owner's entity ID with applicant's  
   - Evidence: M2  

3. **Check C (Direct Settlement Documents)**  
   - Inspect using `inspect("P1","C")`  
   - Validate document number, issuer verification, and validity  
   - Evidence: M3  

4. **Submit Report**  
   - After inspecting all applicable checks  
   - Use `submit_report("P1",{checks:[...],decision:...})`  
   - Decision: approve if all findings are consistent, request_changes if defective

## Cautions
- Always inspect checks A and C when settlement_channel is direct
- Verify findings match attribute conditions
- Defective findings require request_changes decision
- Reserve one call for submission

Current observations and environment feedback always override this skill.