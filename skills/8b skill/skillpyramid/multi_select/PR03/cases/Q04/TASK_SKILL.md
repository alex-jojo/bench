# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by inspecting applicable checks based on attribute combinations and submitting a decision (approve or request_changes).

## Possible Strategies
1. **Determine Applicable Checks**: Use attribute combinations to identify which checks (A, B, C, E) apply to the current application.
2. **Inspect Materials**: Perform `inspect` calls for applicable checks to gather findings and evidence IDs.
3. **Submit Report**: Compile findings into a report and decide whether to approve or request changes based on defectiveness.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (no attribute dependency observed).
- **Check B (Account Ownership)**: Applicable when `supplier_tier = "standard"` (observed in trajectory R15).
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel = "direct"` (observed in trajectory R15).
- **Check E (Data Processing Terms)**: Applicable when `data_access = "personal"` (observed in trajectory R12).

## Execution Checklist
1. **Inspect Check A**:
   - **Action**: `inspect("P1", "A")`
   - **Check**: Applicant's name matches credential.
   - **Evidence ID**: M1 (from material_handles).

2. **Inspect Check B**:
   - **Action**: `inspect("P1", "B")`
   - **Check**: Account owner's entity ID matches applicant's.
   - **Evidence ID**: M2 (from material_handles).

3. **Inspect Check C**:
   - **Action**: `inspect("P1", "C")`
   - **Check**: Document number, issuer verification, and validity on the application date.
   - **Evidence ID**: M3 (from material_handles).

4. **Inspect Check E**:
   - **Action**: `inspect("P1", "E")`
   - **Check**: Purpose limitations, access controls, and deletion terms are present.
   - **Evidence ID**: M5 (from material_handles).

5. **Submit Report**:
   - **Action**: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - **Decision**: 
     - **Approve** if all findings are consistent.
     - **Request Changes** if any finding is defective (e.g., `account_owner_mismatch` in Check B).

## Cautions
- **Attribute Dependencies**: Ensure checks are applied based on the current application's attributes (e.g., `settlement_channel = "direct"` for Check C).
- **Defective Material**: If any finding is defective (e.g., `subject_identity_mismatch` in Check A), use `request_changes`.
- **Budget Constraints**: Reserve one call for submission to avoid exceeding the tool_call_budget.
- **Unresolved Checks**: Check D and F are not applicable based on current attributes and may be skipped.

Current observations and environment feedback always override this skill.