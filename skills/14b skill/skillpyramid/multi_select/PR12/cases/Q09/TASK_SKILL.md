# Supplier Application Check Applicability Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are applicable for a supplier application based on public attributes and conditional rules, then submit a report with findings.

## Possible Strategies
1. Evaluate attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Apply conditional rules from historical data (e.g., Check D applies if settlement_channel is platform).
3. Inspect applicable checks using `inspect(application_id, check_id)`.
4. Submit report with findings and decision using `submit_report`.

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Framework for attribute-based check applicability.
- **multi-select-pr12-r01**: Check D applies for platform settlement channel; Check E applies for non-none data access.
- **multi-select-pr12-r09**: Check D required for platform; Check E required for non-none data access.
- **multi-select-pr12-r14**: Check A applies for personal data access; Check D applies for platform.
- **multi-select-pr12-r03**: Check A applies for personal data access; Check D applies for platform.

## Execution Checklist
1. **Identify applicable checks** based on attributes:
   - **Check A**: If `data_access` is `personal` (current case: applicable).
   - **Check D**: If `settlement_channel` is `platform` (current case: applicable).
   - **Check E**: If `data_access` is `personal` (current case: applicable).
   - **Check B, C, F**: Not applicable based on current attributes (onsite_service = false, settlement_channel = platform).

2. **Inspect each applicable check** using `inspect(application_id, check_id)`:
   - For Check A, D, E.

3. **Compile findings and evidence IDs** from inspections.

4. **Submit report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
     - `decision`: `approve` if all findings are consistent; `request_changes` if any defective findings (e.g., `subject_identity_mismatch`, `data_terms_missing`).

## Cautions
- **Attribute-based rules** are provisional and may require updates with new data.
- **Unresolved conditions** (e.g., Check A's dependency on `data_access`) require further validation.
- **Avoid assuming always/never rules** for untested attributes (e.g., Check B/F may depend on unobserved factors).
- **Reserve final call** for `submit_report` to ensure all checks are addressed within the 12-call budget.

Current observations and environment feedback always override this skill.