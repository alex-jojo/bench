# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which checks (A-F) are applicable for a supplier application based on public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) and historical patterns.

## Possible Strategies
1. **Attribute Mapping**: Apply rules from historical data to determine which checks are required based on the application's public attributes.
2. **Conditional Inspection**: Inspect checks tentatively if their applicability is unresolved but historically applied (e.g., Check A/B in some cases).
3. **Report Submission**: Include findings from all applicable checks and use `approve` if consistent; use `request_changes` if any defective findings are detected.

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Provides a structured framework for determining check applicability using public attributes and conditional rules.
- **multi-select-pr12-r01**: Indicates Check B applies when `onsite_service` is `true` and Check C applies when `settlement_channel` is `direct`.
- **multi-select-pr12-r14**: Suggests Check A applies when `data_access` is `personal` and Check F applies when `onsite_service` is `true`.
- **multi-select-pr12-r09**: Confirms Check D applies when `settlement_channel` is `platform` and Check E applies when `data_access` is non-`none`.

## Execution Checklist
1. **Evaluate Public Attributes**:
   - `settlement_channel`: `direct`
   - `data_access`: `none`
   - `onsite_service`: `true`
   - `supplier_tier`: `premium`
   - `settlement_region`: `overseas`

2. **Determine Applicable Checks**:
   - **Check C (Direct settlement documents)**: Applicable because `settlement_channel` is `direct` (per multi-select-pr12-r01 and multi-select-pr12-r19).
   - **Check F (Onsite staff credentials)**: Applicable because `onsite_service` is `true` (per multi-select-pr12-r01 and multi-select-pr12-r14).
   - **Check B (Account ownership)**: Tentatively applicable because `onsite_service` is `true` (per multi-select-pr12-r01). Unresolved conditions may require inspection.
   - **Check A (Entity identity)**: Not applicable because `data_access` is `none` (per multi-select-pr12-r14). However, some historical data (e.g., multi-select-pr12-r07) suggests it may be required for premium-tier suppliers, so inspect tentatively.
   - **Check D (Platform payment authorization)**: Not applicable because `settlement_channel` is `direct` (per multi-select-pr12-r01).
   - **Check E (Data processing terms)**: Not applicable because `data_access` is `none` (per multi-select-pr12-r09 and multi-select-pr12-r19).

3. **Inspect Applicable Checks**:
   - Use `inspect(application_id, "C")` for Check C.
   - Use `inspect(application_id, "F")` for Check F.
   - Use `inspect(application_id, "B")` for Check B.
   - Use `inspect(application_id, "A")` for Check A (tentative).

4. **Submit Report**:
   - Include findings and evidence IDs from applicable checks.
   - Use `decision: "approve"` if all findings are consistent; use `decision: "request_changes"` if any finding is defective.

## Cautions
- **Unresolved Conditions**: Some checks (e.g., A, B) have unresolved dependencies on attributes. Inspect them tentatively to avoid missing potential requirements.
- **Budget Constraints**: Use the 12-call budget efficiently. Prioritize checks with confirmed rules (e.g., C, F) before inspecting unresolved cases (e.g., A, B).
- **Material Consistency**: Inspect even if material appears defective, as defective material can still earn a reward (per historical records).

Current observations and environment feedback always override this skill.