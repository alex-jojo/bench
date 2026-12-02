# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations and submitting compliant reports with findings and evidence.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required documentation for applicable checks
3. Compile findings and submit a decision using the submit_report tool

## Retrieved Lessons
- Checks are Boolean functions of up to two attributes
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check A (Entity Identity) is always required
- Check E (Data Processing Terms) applies only to personal data access
- Check F (Onsite Staff Credentials) applies only to onsite services

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Call: inspect("P1", "A")  
   - Verifies applicant name matches credential  
   - Expected finding: consistent  

2. **Inspect Check C (Direct Settlement Documents)**  
   - Call: inspect("P1", "C")  
   - Validates document number, issuer verification, and validity  
   - Expected finding: direct_settlement_material_invalid (if defective)  

3. **Submit Report**  
   - Call: submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "M3"}  
       ],  
       "decision": "request_changes"  
     })  
   - Submits findings and decision based on inspection results  

## Cautions
- Some attribute dependencies (e.g., Check B for premium tiers) may require further testing  
- Monitor tool_call_budget (12 calls max)  
- Defective findings in any applicable check require request_changes decision  
- Always inspect all applicable checks before submission  

Current observations and environment feedback always override this skill.