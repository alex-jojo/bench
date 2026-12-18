# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attributes, inspecting required checks, and submitting a report with findings and a decision.

## Possible Strategies
1. **Mandatory Checks**: Always perform **Check A (Entity Identity)** and **Check B (Account Ownership)** regardless of other attributes.
2. **Attribute-Dependent Checks**:
   - **Check D (Platform Payment Authorization)** if `settlement_channel` is `platform`.
   - **Check F (Onsite Staff Credentials)** if `onsite_service` is `true`.
   - **Check E (Data Processing Terms)** if `data_access` is `anonymous` or `personal`.
   - **Check C (Direct Settlement Documents)** if `settlement_channel` is `direct`.
3. **Unresolved Checks**: Inspect **Check E** even if applicability is unclear due to `data_access` being `anonymous`.
4. **Submission**: After inspecting all applicable checks, submit findings with evidence IDs and decide to approve or request changes based on consistency.

## Retrieved Lessons
- **Check A and B** are always required (from `multi-select-pr06-r05` and `multi-select-pr06-r15`).
- **Check D** applies when `settlement_channel` is `platform` (from `multi-select-pr06-r05`).
- **Check F** applies when `onsite_service` is `true` (from `multi-select-pr06-r05`).
- **Check E** is unresolved but inspected due to `data_access` being `anonymous` (from `multi-select-pr06-r05`).
- **Check C** is inapplicable here as `settlement_channel` is `platform` (from `multi-select-pr06-r03`).

## Execution Checklist
1. **Inspect Check A (Entity Identity)**: Verify applicant's name matches credential.
2. **Inspect Check B (Account Ownership)**: Confirm applicant's entity ID matches account owner.
3. **Inspect Check D (Platform Payment Authorization)**: Validate authorizing entity and signature verification for platform payments.
4. **Inspect Check F (Onsite Staff Credentials)**: Confirm staff credentials are valid and employer matches.
5. **Inspect Check E (Data Processing Terms)**: Ensure purpose limitations, access controls, and deletion terms are present (even if applicability is unresolved).
6. **Compile Findings**: Collect findings and evidence IDs from all inspections.
7. **Submit Report**: 
   - Use `approve` if all findings are consistent.
   - Use `request_changes` if any defective findings are identified.

## Cautions
- **Always inspect Check A and B** regardless of other attributes.
- **Attribute dependencies** may affect check applicability (e.g., `settlement_channel` for Check D).
- **Unresolved checks** like Check E should be inspected even if applicability is unclear.
- **Complete all applicable checks** even if defects are found to ensure compliance with the policy.
- **Do not assume** any check is required solely based on attribute names; follow explicit rules from the policy.

Current observations and environment feedback always override this skill.