# Supplier Application Check Applicability Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six checks (A-F) apply to the current supplier application based on public attributes and conditional rules, then execute inspections and compile findings for submission.

## Possible Strategies
1. **Map checks to attributes** using known rules (e.g., Check D applies if `settlement_channel == "platform"`).
2. **Inspect applicable checks** using `inspect(application_id, check_id)`.
3. **Compile findings** and evidence IDs from inspections.
4. **Submit report** with decision based on findings.

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Framework for conditional check mapping.
- **multi-select-pr12-r09**: Check D applies when `settlement_channel == "platform"`; Check F applies when `onsite_service == true`.
- **multi-select-pr12-r14**: Check B applies when `data_access == "personal"` (not applicable here); Check E applies when `data_access != "none"` (not applicable here).
- **multi-select-pr12-r03**: Check D applies when `settlement_channel == "platform"`; Check F applies when `onsite_service == true`.

## Execution Checklist
1. **Identify attributes**:
   - `settlement_channel == "platform"` → Check D applies.
   - `onsite_service == true` → Check F applies.
   - `data_access == "none"` → Check E does not apply.
   - `settlement_region == "domestic"` → No direct rule for Check B.
   - `supplier_tier == "standard"` → No direct rule for Check A.

2. **Inspect applicable checks**:
   - **Check D (Platform payment authorization)**: `inspect("P1", "D")`.
   - **Check F (Onsite staff credentials)**: `inspect("P1", "F")`.
   - **Check B (Account ownership)**: Tentatively inspect if `onsite_service == true` (as per R01).

3. **Compile findings**:
   - Use findings and evidence IDs from inspections for each applicable check.
   - If any finding is defective (e.g., `subject_identity_mismatch`), use `request_changes`.

4. **Submit report**:
   - Include only applicable checks with findings and evidence IDs.
   - Decision: `approve` if all findings are consistent; `request_changes` otherwise.

## Cautions
- **Check applicability rules** may conflict across retrieved skills (e.g., Check B's dependency on `onsite_service` vs. `data_access`).
- **Budget constraints** require efficient inspection ordering (e.g., prioritize checks with confirmed rules first).
- **Defective material** still requires inspection (e.g., Check D may return `platform_authorization_invalid` even if applicable).

Current observations and environment feedback always override this skill.