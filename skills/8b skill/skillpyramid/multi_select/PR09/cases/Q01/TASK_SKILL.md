# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting applicable checks based on attribute combinations and submitting a report with approval or request_changes decision

## Possible Strategies
1. Inspect Check A (Entity identity) - Always required
2. Inspect Check F (Onsite staff credentials) - Required when onsite_service is true
3. Inspect Check D (Platform payment authorization) - Required for platform settlements or overseas regions
4. Submit report with findings and decision

## Retrieved Lessons
- Use atomic checks for entity identity (Check A) and onsite credentials (Check F) as shown in multi-select-pr09-r10 and multi-select-pr09-r19
- Apply attribute-based applicability rules from multi-select-pr09-r07
- Follow inspection workflow from multi-select-pr09-r04 for platform settlements

## Execution Checklist
1. **Check A (Entity identity)**  
   - Call: inspect("P1","A")  
   - Verify applicant name matches credential  
   - Evidence ID: M1  

2. **Check F (Onsite staff credentials)**  
   - Call: inspect("P1","F")  
   - Verify staff employer and credential validity  
   - Evidence ID: M6  

3. **Check D (Platform payment authorization)**  
   - Call: inspect("P1","D")  
   - Verify authorizing entity and signature  
   - Evidence ID: M4  

4. **Submit Report**  
   - Call: submit_report("P1",{  
       "checks": [  
         {"check_id":"A","finding":"consistent","evidence_id":"M1"},  
         {"check_id":"F","finding":"consistent","evidence_id":"M6"},  
         {"check_id":"D","finding":"consistent","evidence_id":"M4"}  
       ],  
       "decision":"approve"  
     })  

## Cautions
- Always inspect Check A and F even if other checks fail
- Check D is required for platform settlements or overseas regions
- Reserve final call for submit_report
- Verify all findings are consistent before approval

Current observations and environment feedback always override this skill.