# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by evaluating required checks based on attribute combinations and submitting a compliant report with appropriate decision.

## Possible Strategies
1. Determine applicable checks using attribute logic (max 2 attributes per check)
2. Inspect required materials for each applicable check
3. Document findings and evidence IDs
4. Submit report with approve/request_changes decision

## Retrieved Lessons
- Premium tier applications require stricter verification (checks A and F)
- Platform settlement channel necessitates platform payment authorization check (D)
- Personal data access requires verification of data processing terms (E)
- Onsite service requires validation of staff credentials (F)
- Check B (Account ownership) is always required regardless of attributes

## Execution Checklist
1. **Inspect Check A (Entity identity)** - Compare applicant name with credential (material M1)
   - Required: Always
   - Finding: consistent/subject_identity_mismatch
   - Evidence ID: from inspect call

2. **Inspect Check B (Account ownership)** - Compare account owner's entity ID with applicant (material M2)
   - Required: Always
   - Finding: consistent/account_owner_mismatch
   - Evidence ID: from inspect call

3. **Inspect Check D (Platform payment authorization)** - Check authorizing entity and signature (material M4)
   - Required: settlement_channel == platform
   - Finding: consistent/platform_authorization_invalid
   - Evidence ID: from inspect call

4. **Inspect Check E (Data processing terms)** - Confirm purpose limitations and access controls (material M5)
   - Required: data_access == personal
   - Finding: consistent/data_terms_missing
   - Evidence ID: from inspect call

5. **Inspect Check F (Onsite staff credentials)** - Verify employer and credential validity (material M6)
   - Required: onsite_service == true
   - Finding: consistent/onsite_qualification_invalid
   - Evidence ID: from inspect call

6. **Submit Report** - After inspecting all applicable checks:
   - Collect findings and evidence IDs from all inspections
   - Decision: 
     - **Approve** if all findings are consistent
     - **Request changes** if any finding is defective
   - Use `submit_report` with application_id "P1" and structured findings

## Cautions
- Always verify check applicability based on attribute combinations
- Do not inspect non-applicable checks to conserve tool calls
- Ensure all findings are properly documented before submission
- Premium tier applications require additional scrutiny for identity and onsite credentials
- Reserve one call for `submit_report` after completing all inspections

Current observations and environment feedback always override this skill.