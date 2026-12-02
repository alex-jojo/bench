# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all always-required checks (A, B) first
3. Inspect conditional checks based on attribute values
4. Complete all applicable checks even after defects
5. Submit findings with evidence IDs from successful inspections

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) regardless of attributes
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check E (Data Processing Terms) applies when data_access is personal
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Checks C and D are mutually exclusive
- Complete all applicable checks even if defects are found

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Call: inspect("P1", "A")  
   - Verify: Compare applicant's name with credential  
   - Finding: consistent/subject_identity_mismatch  
   - Evidence: M1  

2. **Inspect Check B (Account Ownership)**  
   - Call: inspect("P1", "B")  
   - Verify: Compare account owner's entity ID with applicant's  
   - Finding: consistent/account_owner_mismatch  
   - Evidence: M2  

3. **Inspect Check C (Direct Settlement Documents)**  
   - Call: inspect("P1", "C")  
   - Verify: Check document number, issuer verification, and validity  
   - Finding: consistent/direct_settlement_material_invalid  
   - Evidence: M3  

4. **Inspect Check E (Data Processing Terms)**  
   - Call: inspect("P1", "E")  
   - Verify: Check purpose limitations, access controls, deletion terms  
   - Finding: consistent/data_terms_missing  
   - Evidence: M5  

5. **Inspect Check F (Onsite Staff Credentials)**  
   - Call: inspect("P1", "F")  
   - Verify: Check staff employer and credential validity  
   - Finding: consistent/onsite_qualification_invalid  
   - Evidence: M6  

6. **Submit Report**  
   - Call: submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "C", "finding": "consistent", "evidence_id": "M3"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "M5"},  
         {"check_id": "F", "finding": "consistent", "evidence_id": "M6"}  
       ],  
       "decision": "approve"  
     })  

## Cautions
- Always inspect checks A and B first regardless of attribute values
- Check B may depend on supplier_tier (premium vs. standard) but this is not universally confirmed
- Check E may depend on supplier_tier or settlement_region but this is not fully validated
- Check F may depend on supplier_tier but this is not confirmed
- Complete all applicable checks even if defects are found
- Ensure no duplicate inspections to conserve tool call budget

Current observations and environment feedback always override this skill.