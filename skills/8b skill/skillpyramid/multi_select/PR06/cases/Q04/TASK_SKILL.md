# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate check applicability using attribute combinations, inspect required checks, and submit findings based on material validity.

## Possible Strategies
1. Execute mandatory checks A (Entity identity) and B (Account ownership) first
2. Inspect conditional checks based on current attributes:
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check E (Data processing terms) if data_access is personal
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check F (Onsite staff credentials) if onsite_service is true
3. Submit report with findings from all applicable checks

## Retrieved Lessons
- Always execute Checks A and B regardless of other attributes
- Check C applies when settlement_channel is direct
- Check E may apply when data_access is personal (unresolved dependency)
- Check D applies when settlement_channel is platform
- Check F applies when onsite_service is true

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Verify applicant's name matches credential  
   - Use material handle M1  

2. **Inspect Check B (Account ownership)**  
   - Compare applicant's entity ID with account owner's  
   - Use material handle M2  

3. **Inspect Check C (Direct settlement documents)**  
   - Validate document number, issuer verification, and validity  
   - Use material handle M3  

4. **Inspect Check E (Data processing terms)**  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Use material handle M5  

5. **Submit Report**  
   - Include findings from all inspected checks  
   - Use evidence IDs from inspections  
   - Decision: approve if all findings are consistent, request_changes if any defects found  

## Cautions
- Attribute combinations may affect check applicability
- Check E's applicability conditions remain undetermined
- Always verify material validity before decision
- Budget constraints limit inspection calls (12 available)

Current observations and environment feedback always override this skill.