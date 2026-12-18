# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform a compliance review of supplier applications by determining applicable checks based on attributes, inspecting required checks, and submitting a decision.

## Possible Strategies
1. Execute mandatory checks (A and B) first as they are always required
2. Inspect conditional checks based on application attributes:
   - Check D (Platform payment authorization) when settlement_channel is platform
   - Check F (Onsite staff credentials) when onsite_service is true
   - Check E (Data processing terms) when data_access is personal
3. Submit report with findings and evidence IDs from inspections

## Retrieved Lessons
- Always execute checks A (Entity identity) and B (Account ownership) regardless of other attributes
- Check D applies when settlement_channel is platform
- Check F applies when onsite_service is true
- Check E may apply when data_access is personal
- All applicable checks must be inspected even if defects are found

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Verify applicant's name matches credential  
   - Use material handle M1  

2. **Inspect Check B (Account ownership)**  
   - Compare applicant's entity ID with account owner  
   - Use material handle M2  

3. **Inspect Check D (Platform payment authorization)**  
   - Verify authorizing entity and signature verification  
   - Use material handle M4  

4. **Inspect Check F (Onsite staff credentials)**  
   - Verify staff employer and credential validity  
   - Use material handle M6  

5. **Inspect Check E (Data processing terms)**  
   - Check purpose limitations, access controls, deletion terms  
   - Use material handle M5 (even though applicability is unresolved)  

6. **Submit Report**  
   - Include findings from all inspected checks  
   - Use evidence IDs from inspections  
   - Decision: approve if no defective findings, request_changes otherwise  

## Cautions
- Always inspect mandatory checks (A and B) first
- Conditional checks depend on specific attribute values
- Inspect all checks even if defects are found
- Use exact check IDs and evidence IDs from inspections
- Submit report only after completing all inspections

Current observations and environment feedback always override this skill.