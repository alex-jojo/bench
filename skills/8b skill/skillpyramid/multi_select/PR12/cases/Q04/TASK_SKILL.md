# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required materials, and submit findings with decision based on consistency.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Collect findings and evidence IDs
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- Check C (Direct settlement documents) applies if settlement_channel is direct (confirmed in R20)
- Check E (Data processing terms) applies if data_access is personal (confirmed in R11)
- Checks A and B are always required (confirmed in R14)
- Check F (Onsite staff credentials) requires onsite_service=true (confirmed in R20)

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Application ID: P1  
   - Check ID: A  
   - Verify applicant's name matches credential  

2. **Inspect Check B (Account ownership)**  
   - Application ID: P1  
   - Check ID: B  
   - Compare account owner's entity ID with applicant's  

3. **Inspect Check C (Direct settlement documents)**  
   - Application ID: P1  
   - Check ID: C  
   - Validate document number, issuer verification, and validity for direct channel  

4. **Inspect Check E (Data processing terms)**  
   - Application ID: P1  
   - Check ID: E  
   - Confirm purpose limitations, access controls, and deletion terms for personal data access  

5. **Submit Report**  
   - Application ID: P1  
   - Include findings from checks A, B, C, E  
   - Use `request_changes` if any finding is defective  
   - Reserve one call for submission  

## Cautions
- Check C applicability depends solely on settlement_channel (not region) per R20  
- Always inspect A and B unconditionally  
- Verify material handles match check requirements  
- Complete all checks even if defects are found  

Current observations and environment feedback always override this skill.