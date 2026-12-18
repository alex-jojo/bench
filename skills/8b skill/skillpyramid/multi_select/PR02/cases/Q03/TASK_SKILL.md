# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, and submit a compliant report with approval or change request decision.

## Possible Strategies
1. Use attribute-based conditions to identify applicable checks
2. Inspect all applicable checks to gather evidence
3. Compile findings and evidence IDs
4. Submit a report with appropriate decision

## Retrieved Lessons
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service == "true"` and `supplier_tier == "premium"` (both conditions met)
- **Check B (Account Ownership)**: Required when `supplier_tier == "premium"` (condition met)
- **Check E (Data Processing Terms)**: Required when `data_access == "personal"` (condition met)
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel == "platform"` (condition met)
- **Check A (Entity Identity)**: Always required
- **Check C (Direct Settlement Documents)**: Not required (settlement_channel is "platform")

## Execution Checklist
1. **Check F (Onsite Staff Credentials)**  
   - Call: `inspect("P1", "F")`  
   - Verify: `onsite_service: true` and `supplier_tier: premium`  
   - Expected finding: `onsite_qualification_invalid` if credentials fail  

2. **Check B (Account Ownership)**  
   - Call: `inspect("P1", "B")`  
   - Verify: `supplier_tier: premium`  
   - Expected finding: `account_owner_mismatch` if owner ID fails  

3. **Check E (Data Processing Terms)**  
   - Call: `inspect("P1", "E")`  
   - Verify: `data_access: personal`  
   - Expected finding: `data_terms_missing` if terms are incomplete  

4. **Check D (Platform Payment Authorization)**  
   - Call: `inspect("P1", "D")`  
   - Verify: `settlement_channel: platform`  
   - Expected finding: `platform_authorization_invalid` if authorization fails  

5. **Check A (Entity Identity)**  
   - Call: `inspect("P1", "A")`  
   - Verify: Applicant name matches credential  
   - Expected finding: `subject_identity_mismatch` if names differ  

6. **Submit Report**  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "F", "finding": "...", "evidence_id": "..."},  
         {"check_id": "B", "finding": "...", "evidence_id": "..."},  
         {"check_id": "E", "finding": "...", "evidence_id": "..."},  
         {"check_id": "D", "finding": "...", "evidence_id": "..."},  
         {"check_id": "A", "finding": "...", "evidence_id": "..."}  
       ],  
       "decision": "approve" or "request_changes"  
     })`  

## Cautions
- Always inspect checks with unconditional applicability (Check A) first  
- Complete all checks even if defects are found  
- Verify findings match attribute-dependent rules from retrieved skills  
- Reserve one call for submission (12th call may submit)  

Current observations and environment feedback always override this skill.