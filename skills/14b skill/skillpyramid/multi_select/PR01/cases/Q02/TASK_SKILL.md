# Supplier Review Check Applicability Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six supplier application checks (A-F) are conditionally required based on the application's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. **Attribute Evaluation**: Identify which public attributes are present in the application.
2. **Check Selection**: For each check, determine if its conditions are met by the application's attributes using established rules.
3. **Evidence Collection**: Use the `inspect` tool for applicable checks and record findings and evidence IDs.
4. **Report Compilation**: Submit a report with only applicable checks, using `request_changes` if any finding is defective.

## Retrieved Lessons
- **supplier-review-check-applicability-policy**: Provides a pattern for evaluating check applicability based on public attributes.
- **multi-select-pr01-r10**: Highlights that Check C applies only when `settlement_channel` is **direct** and `settlement_region` is **overseas**.
- **multi-select-pr01-r17**: Emphasizes that Check A applies when `settlement_region` is **domestic**.

## Execution Checklist
1. **Identify Public Attributes**: Confirm the application's `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Determine Applicable Checks**:
   - **Check A** applies if `settlement_region` is **domestic**.
   - **Check B** applies if `supplier_tier` is **premium**.
   - **Check C** applies if `settlement_channel` is **direct** and `settlement_region` is **overseas**.
   - **Check D** applies if `settlement_channel` is **platform**.
   - **Check E** applies if `data_access` is **personal**.
   - **Check F** applies if `onsite_service` is **true**.
3. **Inspect Applicable Checks**:
   - Use `inspect(application_id, check_id)` for each applicable check.
   - Record the `finding` and `evidence_id` from each inspection.
4. **Submit Report**:
   - Include only checks with confirmed applicability (reward=1).
   - Use `submit_report(application_id, report)` with findings and decision.
   - Set decision to `request_changes` if any applicable check has a defective finding; otherwise, use `approve`.

## Cautions
- Do not assume check applicability based on check names alone.
- Always verify attributes against the application profile before inspecting.
- A single example (trajectory) cannot confirm universal rules for check applicability.
- Uninspected checks (e.g., C, D, E, F) may require additional conditions not observed in this case.

Current observations and environment feedback always override this skill.