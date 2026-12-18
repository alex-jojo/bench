# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks (A-F) based on attribute combinations, inspecting required checks, and submitting a compliant report with findings and evidence IDs.

## Possible Strategies
1. **Mandatory Checks (A and B)**: Always inspect entity identity (A) and account ownership (B) regardless of other attributes.
2. **Conditional Checks**: 
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.
3. **Submit Report**: Include findings for all applicable checks and decide to approve or request changes based on results.

## Retrieved Lessons
- **Mandatory Checks**: A and B are always required (from `supplier-checks-applicability`).
- **Conditional Logic**: 
  - Check D applies to platform settlements (from `multi-select-pr08-r05`).
  - Data access level and onsite service status determine E and F applicability (from `supplier-checks-applicability`).

## Execution Checklist
1. **Inspect Check A (Entity Identity)**: 
   - Use `inspect("P1", "A")` to compare applicant name with credential.
   - Verify finding is "consistent" using material handle M1.
2. **Inspect Check B (Account Ownership)**: 
   - Use `inspect("P1", "B")` to compare entity IDs.
   - Verify finding is "consistent" using material handle M2.
3. **Inspect Check D (Platform Payment Authorization)**: 
   - Use `inspect("P1", "D")` since `settlement_channel == "platform"`.
   - Verify authorizing entity and signature using material handle M4.
4. **Submit Report**: 
   - Include findings for A, B, and D with evidence IDs M1, M2, M4.
   - Decision: `approve` if all findings are consistent; `request_changes` if any defects are found.

## Cautions
- **Attribute Dependencies**: Ensure checks are evaluated based on current attribute values (e.g., `data_access == "none"` excludes Check E).
- **Mandatory Checks**: Never skip A and B even if other attributes suggest otherwise.
- **Defective Material**: Defective findings in conditional checks (D) require `request_changes` but do not invalidate mandatory checks.

Current observations and environment feedback always override this skill.