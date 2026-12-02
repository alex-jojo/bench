# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting compliant reports with approval or change request decisions.

## Possible Strategies
1. Use attribute-based rules to determine check applicability
2. Inspect all always-required checks (A, B) first
3. Inspect conditional checks based on attribute values
4. Complete all applicable checks even after defects
5. Submit findings with evidence IDs from successful inspections

## Retrieved Lessons
- Use attribute relationships to determine check applicability (e.g., data_access with check E, settlement_channel with checks C/D)
- Always inspect checks A and B regardless of attributes
- Check C and D are mutually exclusive
- Complete all applicable checks even after defects

## Execution Checklist
1. **Inspect Check A (Entity Identity)**:
   - Verify applicant's name matches credential
   - Use: `inspect("P1","A")`
   - Finding: consistent/subject_identity_mismatch
   - Evidence ID: M1

2. **Inspect Check B (Account Ownership)**:
   - Compare account owner's entity ID with applicant's
   - Use: `inspect("P1","B")`
   - Finding: consistent/account_owner_mismatch
   - Evidence ID: M2

3. **Inspect Check D (Platform Payment Authorization)**:
   - Verify authorizing entity and signature
   - Use: `inspect("P1","D")` (required due to platform settlement channel)
   - Finding: consistent/platform_authorization_invalid
   - Evidence ID: M4

4. **Inspect Check E (Data Processing Terms)**:
   - Check purpose limitations, access controls, deletion terms
   - Use: `inspect("P1","E")` (required due to personal data access)
   - Finding: consistent/data_terms_missing
   - Evidence ID: M5

5. **Submit Report**:
   - Include findings from all applicable checks
   - Use: `submit_report("P1",{checks:[...],decision:"approve/request_changes"})`
   - Reserve one call for submission

## Cautions
- Attribute values may change during inspection
- Defective material may require reinspection
- Check B may depend on supplier_tier (premium vs. standard)
- Check E may depend on settlement_region or supplier_tier
- Always complete all applicable checks even after defects
- Check C and D are mutually exclusive

Current observations and environment feedback always override this skill.