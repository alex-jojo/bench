# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute dependencies, inspecting required materials, and submitting a report with a decision.

## Possible Strategies
1. Inspect entity identity (A) and account ownership (B) checks first as they are always required
2. Inspect direct settlement documents (C) when settlement_channel is direct
3. Inspect onsite staff credentials (F) when onsite_service is true
4. Aggregate findings from all applicable checks
5. Submit report with findings and decision

## Retrieved Lessons
- Always require entity verification checks (A/B) through the shared skill
- Conditional checks (C/F) depend on specific attribute combinations
- Must complete mandatory checks before conditional inspections
- No attribute dependencies for core entity verification

## Execution Checklist
1. **Inspect Entity Identity (A)**  
   - Call: `inspect("P1", "A")`  
   - Check if applicant's name matches credential  

2. **Inspect Account Ownership (B)**  
   - Call: `inspect("P1", "B")`  
   - Verify account owner's entity ID matches applicant's  

3. **Inspect Direct Settlement Documents (C)**  
   - Call: `inspect("P1", "C")`  
   - Check document number, issuer verification, and validity for direct settlements  

4. **Inspect Onsite Staff Credentials (F)**  
   - Call: `inspect("P1", "F")`  
   - Verify staff member's employer and credential validity  

5. **Submit Report**  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "...", "evidence_id": "..."},  
         {"check_id": "B", "finding": "...", "evidence_id": "..."},  
         {"check_id": "C", "finding": "...", "evidence_id": "..."},  
         {"check_id": "F", "finding": "...", "evidence_id": "..."}  
       ],  
       "decision": "approve/request_changes"  
     })`  

## Cautions
- Policy may require checks based on attribute combinations not immediately obvious
- Material defects may require additional inspections
- Attribute values may affect multiple checks simultaneously
- Always complete entity checks before proceeding to other validations

Current observations and environment feedback always override this skill.