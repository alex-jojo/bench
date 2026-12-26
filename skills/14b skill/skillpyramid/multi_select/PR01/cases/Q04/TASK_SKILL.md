# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier application checks (A-F) are applicable based on the application's public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), inspect those checks, and submit a report with findings.

## Possible Strategies
1. **Attribute Evaluation**: Map each check to its relevant attributes based on historical patterns (e.g., Check C applies when settlement_channel is direct).
2. **Check Selection**: Inspect checks that match the current application's attributes (e.g., Check C for direct settlement, Check E for personal data access).
3. **Evidence Collection**: Record findings and evidence IDs from each inspection.
4. **Report Compilation**: Include only applicable checks in the report, using `request_changes` if any finding is defective.

## Retrieved Lessons
- **supplier-review-check-applicability-policy**: Abstract pattern for determining check applicability based on public attributes.
- **multi-select-pr01-r04**: Check C applies when settlement_channel is direct; Check E applies when data_access is personal.
- **multi-select-pr01-r11**: Check A applies when data_access is personal; Check E applies when data_access is personal.
- **multi-select-pr01-r19**: Check C may apply when settlement_channel is direct; Check E applies when data_access is personal.

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - **Check C (Direct settlement documents)**: Applicable when `settlement_channel == "direct"`.
   - **Check E (Data processing terms)**: Applicable when `data_access == "personal"`.
   - **Check A (Entity identity)**: Applicable when `data_access == "personal"` (based on historical patterns).
2. **Inspect checks** using the `inspect(application_id, check_id)` tool:
   - For Check C: `inspect("P1", "C")`
   - For Check E: `inspect("P1", "E")`
   - For Check A: `inspect("P1", "A")`
3. **Compile findings** from inspections, including evidence IDs.
4. **Submit report** using `submit_report("P1", report)`:
   - Include only checks with confirmed applicability (reward=1).
   - Use `decision: "request_changes"` if any applicable check has a defective finding (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`, `data_terms_missing`).
   - Use `decision: "approve"` if all applicable checks are consistent.

## Cautions
- **Avoid assuming check applicability** based on check names alone (e.g., Check A is not automatically required by "entity identity").
- **Strictly follow attribute-based conditions** (e.g., Check D is only applicable for platform settlements).
- **Complete all inspections** before submission to ensure no applicable checks are missed.
- **Reserve one call** for final submission to avoid tool_call_budget_exhausted.

Current observations and environment feedback always override this skill.