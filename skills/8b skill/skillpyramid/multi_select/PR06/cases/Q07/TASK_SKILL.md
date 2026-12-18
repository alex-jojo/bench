# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on the application's attributes, inspecting required materials, and submitting a decision.

## Possible Strategies
1. **Mandatory Checks**: Always inspect Check A (Entity Identity) and Check B (Account Ownership) first.
2. **Conditional Checks**: Inspect checks based on attribute values:
   - Check C (Direct Settlement Documents) if `settlement_channel` is `direct`.
   - Check F (Onsite Staff Credentials) if `onsite_service` is `true`.
3. **Unresolved Checks**: Inspect Check D (Platform Payment Authorization) and Check E (Data Processing Terms) if additional attributes suggest applicability.
4. **Submission**: After inspecting all applicable checks, submit findings and decide to approve or request changes.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Verify the applicant's name matches the credential.
- **Check B (Account Ownership)**: Always required. Compare the account owner's entity ID with the applicant's.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is `direct`.
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is `true`.
- **Check D and E**: Applicability depends on unresolved attributes (e.g., `settlement_region`, `data_access`).

## Execution Checklist
1. **Step 1**: Inspect Check A using `inspect("P1", "A")`.
2. **Step 2**: Inspect Check B using `inspect("P1", "B")`.
3. **Step 3**: Inspect Check C using `inspect("P1", "C")` (since `settlement_channel` is `direct`).
4. **Step 4**: Inspect Check F using `inspect("P1", "F")` (since `onsite_service` is `true`).
5. **Step 5**: Submit report with findings from all applicable checks using `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`.

## Cautions
- **Always inspect mandatory checks (A and B) first** to ensure foundational verification.
- **Attribute dependencies** for conditional checks (C, F) must align with the application's profile.
- **Defective findings** in any check require `request_changes`, but continue inspecting other applicable checks.
- **Unresolved checks (D, E)** may require additional inspections if new evidence emerges.

Current observations and environment feedback always override this skill.