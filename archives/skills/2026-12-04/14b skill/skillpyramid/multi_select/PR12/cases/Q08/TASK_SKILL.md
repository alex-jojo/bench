# Supplier Application Check Applicability Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are required for a supplier application based on public attributes and conditional rules, then submit a review report.

## Possible Strategies
1. **Attribute Evaluation**: Use the application's public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.
2. **Check Selection**: Apply rules from historical data:
   - **Check E** applies when `data_access = personal`.
   - **Check D** applies when `settlement_channel = platform`.
   - **Check A** and **Check B** may apply for `supplier_tier = premium` or `data_access = personal` (provisional).
   - **Check C** and **Check F** are skipped based on current attributes (`settlement_channel = platform`, `onsite_service = false`).
3. **Inspection**: Use `inspect(application_id, check_id)` for each applicable check.
4. **Report Compilation**: Submit findings with `submit_report`, using `approve` if all findings are consistent, or `request_changes` if any are defective.

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Provides a framework for selecting checks based on attributes.
- **multi-select-pr12-r07**: Confirms Check E is required for `data_access = personal` and Check D for `settlement_channel = platform`.
- **multi-select-pr12-r04**: Highlights that Check A and B may be required for `supplier_tier = premium` or `data_access = personal`.
- **multi-select-pr12-r14**: Notes Check A and B may apply when `data_access = personal`, even if conditions are unresolved.

## Execution Checklist
1. **Identify Applicable Checks**:
   - Use `data_access = personal` → Check E.
   - Use `settlement_channel = platform` → Check D.
   - Use `supplier_tier = premium` → Check A and B (provisional).
   - Skip Check C and F based on current attributes.
2. **Inspect Checks**:
   - Call `inspect("P1", "E")` for data processing terms.
   - Call `inspect("P1", "D")` for platform payment authorization.
   - Call `inspect("P1", "A")` for entity identity.
   - Call `inspect("P1", "B")` for account ownership.
3. **Compile Report**:
   - Include findings and evidence IDs from inspections.
   - Use `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `platform_authorization_invalid`).
   - Use `approve` if all findings are consistent.
4. **Submit Report**:
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" })`.

## Cautions
- **Provisional Rules**: Check A and B applicability for `supplier_tier = premium` or `data_access = personal` is not fully confirmed; inspect them as per historical patterns.
- **No Always/Never Rules**: Single-trajectory data cannot confirm universal rules. Avoid assuming checks are always required unless explicitly tied to attributes.
- **Budget Constraints**: Limit inspections to 4 checks (A, B, D, E) to stay within 12-call budget.
- **Defective Materials**: Even if material is defective, inspect all applicable checks and use `request_changes` if findings are inconsistent.

Current observations and environment feedback always override this skill.