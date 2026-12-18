# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting material evidence, and submitting a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Determine applicable checks using attribute-based rules from the retrieved skill
2. Inspect each applicable check's material evidence
3. Compile findings and evidence IDs from successful inspections
4. Submit a final decision based on findings consistency

## Retrieved Lessons
- Always inspect Check A (Entity Identity) first as it's universally required
- Check B (Account Ownership) applies when supplier_tier is standard or data_access is anonymous
- Check D (Platform Authorization) is required for platform settlement_channel
- Check F (Onsite Credentials) is required when onsite_service is true
- Data processing terms (Check E) only apply to personal data_access
- Direct settlement documents (Check C) only apply to direct settlement_channel

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Call: inspect("P1", "A")  
   - Verify: Compare applicant's name with credential (finding: consistent/subject_identity_mismatch)  
   - Evidence: Use material_handle "M1"  

2. **Check B (Account Ownership)**  
   - Call: inspect("P1", "B")  
   - Verify: Compare account owner's entity ID with applicant's (finding: consistent/account_owner_mismatch)  
   - Evidence: Use material_handle "M2"  

3. **Check D (Platform Authorization)**  
   - Call: inspect("P1", "D")  
   - Verify: Validate authorizing entity and signature (finding: consistent/platform_authorization_invalid)  
   - Evidence: Use material_handle "M4"  

4. **Check F (Onsite Credentials)**  
   - Call: inspect("P1", "F")  
   - Verify: Confirm staff employer and credential validity (finding: consistent/onsite_qualification_invalid)  
   - Evidence: Use material_handle "M6"  

5. **Final Submission**  
   - Call: submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
         {"check_id": "F", "finding": "consistent", "evidence_id": "M6"}  
       ],  
       "decision": "approve"  
     })  

## Cautions
- Always complete all applicable checks even if defects are found
- Defective findings (e.g., account_owner_mismatch) require continuing with other checks
- The policy may differ from surface-level attribute correlations
- Ensure all checks are inspected before submission
- Use "request_changes" if any findings are defective, otherwise use "approve"

Current observations and environment feedback always override this skill.