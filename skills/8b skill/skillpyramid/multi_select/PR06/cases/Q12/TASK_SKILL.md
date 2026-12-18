# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attributes, inspecting required checks, and submitting a report with findings and a decision.

## Possible Strategies
1. **Mandatory Checks**: Always inspect **Check A (Entity Identity)** and **Check B (Account Ownership)** regardless of other attributes.
2. **Conditional Checks**: Inspect **Check D (Platform Payment Authorization)** if `settlement_channel` is `platform`. Inspect **Check F (Onsite Staff Credentials)** if `onsite_service` is `true`.
3. **Defect Handling**: If any check has a defective finding, continue inspecting all applicable checks before finalizing the report.

## Retrieved Lessons
- **Mandatory Checks (A and B)**: Always required, verified through entity identity and account ownership.
- **Conditional Checks (D and F)**: Dependent on `settlement_channel` and `onsite_service` attributes.
- **Tool Call Budget**: 12 calls available, prioritize mandatory checks first.

## Execution Checklist
1. **Inspect Check A (Entity Identity)**:
   - Command: `inspect("P1", "A")`
   - Verify applicant's name matches the credential.
2. **Inspect Check B (Account Ownership)**:
   - Command: `inspect("P1", "B")`
   - Verify applicant's entity ID matches the account owner's ID.
3. **Inspect Check D (Platform Payment Authorization)**:
   - Command: `inspect("P1", "D")`
   - Required because `settlement_channel` is `platform`.
4. **Inspect Check F (Onsite Staff Credentials)**:
   - Command: `inspect("P1", "F")`
   - Required because `onsite_service` is `true`.
5. **Submit Report**:
   - Command: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include findings and evidence IDs from inspections. Use `request_changes` if any finding is defective.

## Cautions
- **Attribute Dependencies**: Ensure checks are applied based on attribute combinations (e.g., `settlement_channel` for D, `onsite_service` for F).
- **Defect Handling**: Continue inspecting all applicable checks even after finding a defect.
- **Tool Call Budget**: Conserve calls by prioritizing mandatory checks first and avoiding irrelevant inspections.

Current observations and environment feedback always override this skill.