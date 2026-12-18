# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application by determining applicable checks based on public attributes, inspecting required materials, and submitting a report with approval or request_changes decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the retrieved rules
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report and submit decision

## Retrieved Lessons
- Checks A-F have specific attribute dependencies:
  - A: Always required
  - B: Required if supplier_tier=premium or settlement_region=overseas
  - C: Required if settlement_channel=direct
  - D: Required if settlement_channel=platform
  - E: Required if data_access=personal or supplier_tier=premium
  - F: Required if onsite_service=true

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using material_handle M1  
   - Verify applicant name matches credential name  

2. **Check B (Account Ownership)**  
   - Inspect using material_handle M2  
   - Confirm account owner entity ID matches applicant  

3. **Check D (Platform Payment Authorization)**  
   - Inspect using material_handle M4  
   - Validate authorizing entity and signature verification  

4. **Check E (Data Processing Terms)**  
   - Inspect using material_handle M5  
   - Ensure purpose limitations, access controls, and deletion terms exist  

5. **Check F (Onsite Staff Credentials)**  
   - Inspect using material_handle M6  
   - Verify staff employer matches applicant and credentials are valid  

6. **Submit Report**  
   - Compile findings from inspections  
   - Use submit_report with application_id=P1  
   - Decision: approve if all findings are consistent, else request_changes  

## Cautions
- Policy may require checks based on attribute combinations not immediately obvious from names
- Ensure all applicable checks are inspected before submission
- Material defects may require additional inspections but do not affect applicability determination

Current observations and environment feedback always override this skill.