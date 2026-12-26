# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attributes, inspecting required materials, and submitting a compliant report with approval or change request decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect required materials for each applicable check
3. Compile findings with evidence IDs
4. Submit a report with approval or change request decision

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A (Entity identity) is always required
  - Check B (Account ownership) is always required
  - Check D (Platform payment authorization) required when settlement_channel is platform
  - Check E (Data processing terms) required when data_access is personal
  - Check F (Onsite staff credentials) required when onsite_service is true

## Execution Checklist
1. **Inspect Check A (Entity identity)**  
   - Call: inspect("P1", "A")  
   - Evidence: M1  
   - Verify: Compare applicant's name with credential  

2. **Inspect Check B (Account ownership)**  
   - Call: inspect("P1", "B")  
   - Evidence: M2  
   - Verify: Compare account owner's entity ID with applicant's  

3. **Inspect Check D (Platform payment authorization)**  
   - Call: inspect("P1", "D")  
   - Evidence: M4  
   - Verify: Check authorizing entity and signature verification  

4. **Inspect Check E (Data processing terms)**  
   - Call: inspect("P1", "E")  
   - Evidence: M5  
   - Verify: Confirm purpose limitations, access controls, and deletion terms  

5. **Inspect Check F (Onsite staff credentials)**  
   - Call: inspect("P1", "F")  
   - Evidence: M6  
   - Verify: Confirm staff employer and credential validity  

6. **Submit Report**  
   - Call: submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "...", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "...", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "...", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "...", "evidence_id": "M5"},  
         {"check_id": "F", "finding": "...", "evidence_id": "M6"}  
       ],  
       "decision": "approve/request_changes"  
     })  

## Cautions
- Always inspect checks even if material is defective
- Ensure no duplicate checks in report
- Decision depends on findings consistency
- Attribute values must be accurate for correct applicability determination
- Budget allows 12 calls (inspect + submit)

Current observations and environment feedback always override this skill.