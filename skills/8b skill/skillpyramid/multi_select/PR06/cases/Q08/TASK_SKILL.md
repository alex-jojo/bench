# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes and submitting findings with evidence IDs. The skill ensures all required checks are executed and a decision is made based on inspection results.

## Possible Strategies
1. Always execute mandatory checks (A and B) for entity identity and account ownership.
2. Inspect attribute-dependent checks (C, D, E, F) based on the application's attributes.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Verify applicant's name matches credential.
- **Check B (Account Ownership)**: Always required. Compare applicant's entity ID with account owner's.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is `platform`.
- **Check E (Data Processing Terms)**: Required when `data_access` is `personal` or `anonymous`.
- **Check C (Direct Settlement Documents)**: Only applicable if `settlement_channel` is `direct`.
- **Check F (Onsite Staff Credentials)**: Only applicable if `onsite_service` is `true`.

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Command: `inspect("P1", "A")`  
   - Verify applicant's name matches credential.  
   - Expected finding: `consistent` if no mismatch.

2. **Inspect Check B (Account Ownership)**  
   - Command: `inspect("P1", "B")`  
   - Compare applicant's entity ID with account owner's.  
   - Expected finding: `consistent` if IDs match.

3. **Inspect Check D (Platform Payment Authorization)**  
   - Command: `inspect("P1", "D")`  
   - Validate authorizing entity and signature verification.  
   - Required because `settlement_channel` is `platform`.

4. **Inspect Check E (Data Processing Terms)**  
   - Command: `inspect("P1", "E")`  
   - Confirm purpose limitations, access controls, and deletion terms.  
   - Required because `data_access` is `personal`.

5. **Submit Report**  
   - Command: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings and evidence IDs from all inspected checks.  
   - Use `request_changes` if any finding is defective (e.g., identity mismatch, invalid authorization).

## Cautions
- Always inspect mandatory checks (A and B) regardless of other attributes.
- Attribute-dependent checks (C, D, E, F) may have unresolved applicability rules; inspect based on explicit attribute triggers.
- Complete all applicable checks even if defects are found to ensure compliance with the policy.
- Ensure findings match inspection evidence and application attributes.
Current observations and environment feedback always override this skill.