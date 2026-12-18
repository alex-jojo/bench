# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by identifying applicable checks based on attribute combinations, inspecting materials, and submitting findings according to policy rules.

## Possible Strategies
1. Identify applicable checks using attribute relationships
2. Execute mandatory checks (A and B) first
3. Inspect conditional checks based on attributes
4. Compile findings and submit report

## Retrieved Lessons
- Always execute checks A and B for entity verification
- Conditional checks (C, E, F) depend on specific attributes
- Use inspect for each applicable check
- Submit report with findings and evidence IDs

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect application_id=P1, check_id=A  
   - Verify applicant name matches credential  

2. **Check B (Account Ownership)**  
   - Inspect application_id=P1, check_id=B  
   - Compare entity ID with account owner  

3. **Check C (Direct Settlement Documents)**  
   - Inspect application_id=P1, check_id=C  
   - Validate document number and issuer record for direct channel  

4. **Check E (Data Processing Terms)**  
   - Inspect application_id=P1, check_id=E  
   - Confirm purpose limitations and deletion terms for personal data access  

5. **Check F (Onsite Staff Credentials)**  
   - Inspect application_id=P1, check_id=F  
   - Verify staff employer and credential validity for onsite service  

6. **Submit Report**  
   - Compile findings from all applicable checks  
   - Use `submit_report` with checks and decision  

## Cautions
- Mandatory checks (A/B) must precede conditional checks  
- Attribute dependencies may require additional inspections  
- Tool call budget is limited to 12 actions  
- Defective findings require request_changes decision  
Current observations and environment feedback always override this skill.