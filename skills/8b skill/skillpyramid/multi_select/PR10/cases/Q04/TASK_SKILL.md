# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier application compliance by inspecting applicable checks (A-F) based on public attributes and submit a decision.  

## Possible Strategies  
1. Use attribute combinations to determine applicable checks  
2. Inspect each applicable check to obtain findings and evidence IDs  
3. Compile findings into a report and submit decision  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**:  
  - Check A (Entity Identity) is always required  
  - Check B (Account Ownership) required if settlement_region=overseas  
  - Check C (Direct Settlement Documents) required if settlement_channel=direct  
  - Check E (Data Processing Terms) required if data_access=personal  
  - Check F (Onsite Staff Credentials) required if onsite_service=true  

## Execution Checklist  
1. **Check A (Entity Identity)**  
   - Action: `inspect("P1", "A")`  
   - Verify: Applicant name matches credential name  

2. **Check B (Account Ownership)**  
   - Action: `inspect("P1", "B")`  
   - Verify: Account owner entity ID matches applicant  

3. **Check C (Direct Settlement Documents)**  
   - Action: `inspect("P1", "C")`  
   - Verify: Document validity, issuer records, and application date  

4. **Check E (Data Processing Terms)**  
   - Action: `inspect("P1", "E")`  
   - Verify: Purpose limitations, access controls, and deletion terms exist  

5. **Submit Report**  
   - Action: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "...", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "...", "evidence_id": "M2"},  
         {"check_id": "C", "finding": "...", "evidence_id": "M3"},  
         {"check_id": "E", "finding": "...", "evidence_id": "M5"}  
       ],  
       "decision": "approve" or "request_changes"  
     })`  

## Cautions  
- Always inspect required checks even if attributes suggest applicability  
- Use findings from inspections to determine final decision  
- Reserve one call for submission (12th call)  

Current observations and environment feedback always override this skill.