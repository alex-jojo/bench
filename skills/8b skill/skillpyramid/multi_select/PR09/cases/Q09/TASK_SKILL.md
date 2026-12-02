# Supplier Application Review with Attribute-Driven Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute conditions and submitting a decision (approve/request_changes) after verifying all applicable checks.

## Possible Strategies
1. **Determine Applicable Checks**: Use attribute combinations to identify which checks (A, D, E) apply based on the current profile.
2. **Inspect Required Checks**: Execute inspections for applicable checks using the `inspect` tool.
3. **Compile Findings**: Collect findings and evidence IDs from inspections.
4. **Submit Report**: Use `submit_report` with findings and decision based on defect presence.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Verify applicant name matches credential.
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == platform`.
- **Check E (Data Processing Terms)**: Required if `data_access == personal`.
- **Check B (Account Ownership)**: Not applicable for `supplier_tier == standard`.
- **Check C (Direct Settlement Documents)**: Not applicable for `settlement_channel == platform`.
- **Check F (Onsite Staff Credentials)**: Not applicable for `onsite_service == false`.

## Execution Checklist
1. **Check A**: 
   - **Action**: `inspect("P1", "A")`
   - **Condition**: Always required.
   - **Finding**: Verify "consistent" or defect (e.g., "subject_identity_mismatch").
   - **Evidence ID**: From inspection result (e.g., "M1").

2. **Check D**: 
   - **Action**: `inspect("P1", "D")`
   - **Condition**: `settlement_channel == platform`.
   - **Finding**: Verify "consistent" or defect (e.g., "platform_authorization_invalid").
   - **Evidence ID**: From inspection result (e.g., "M4").

3. **Check E**: 
   - **Action**: `inspect("P1", "E")`
   - **Condition**: `data_access == personal`.
   - **Finding**: Verify "consistent" or defect (e.g., "data_terms_missing").
   - **Evidence ID**: From inspection result (e.g., "M5").

4. **Submit Report**: 
   - **Action**: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - **Condition**: After inspecting all applicable checks.
   - **Decision**: 
     - **Approve** if all findings are "consistent".
     - **Request Changes** if any finding is defective.

## Cautions
- **Check A** must always be inspected, even if other checks fail.
- **Check D** and **E** depend on specific attribute values (`platform` and `personal`).
- **Check B, C, F** are not applicable for this profile and should be skipped.
- Reserve one call for `submit_report` after completing all inspections.
- Ensure all findings are included in the report, even if defects are found.

Current observations and environment feedback always override this skill.