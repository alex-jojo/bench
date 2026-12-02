# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-based check applicability and submit findings according to policy rules.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Compile findings and decide approval status

## Retrieved Lessons
- **Check C (Direct settlement documents)** applies when settlement_channel is "direct" (current value: direct)
- **Checks A and B (Entity identity/Account ownership)** apply for premium-tier suppliers (current value: premium)
- **Check E (Data processing terms)** applies only if data_access is "personal" (current value: anonymous)
- **Check F (Onsite staff credentials)** applies only if onsite_service is true (current value: false)
- **Check D (Platform authorization)** applies only if settlement_channel is "platform" (current value: direct)

## Execution Checklist
1. **Inspect Check C (Direct settlement documents)**  
   - Call: inspect("P1", "C")  
   - Material: M3  
   - Verify document number, issuer verification, and validity on application date  

2. **Inspect Check A (Entity identity)**  
   - Call: inspect("P1", "A")  
   - Material: M1  
   - Compare applicant's name with credential  

3. **Inspect Check B (Account ownership)**  
   - Call: inspect("P1", "B")  
   - Material: M2  
   - Compare account owner's entity ID with applicant's  

4. **Submit Report**  
   - Call: submit_report("P1", {  
     "checks": [  
       {"check_id": "C", "finding": "consistent", "evidence_id": "E1"},  
       {"check_id": "A", "finding": "consistent", "evidence_id": "E2"},  
       {"check_id": "B", "finding": "consistent", "evidence_id": "E3"}  
     ],  
     "decision": "approve"  
   })  

## Cautions
- Ensure all applicable checks are inspected before submission  
- Verify findings match material evidence  
- Budget constraints limit to 12 calls (reserve one for submission)  
- Premium tier requires mandatory checks A and B  

Current observations and environment feedback always override this skill.