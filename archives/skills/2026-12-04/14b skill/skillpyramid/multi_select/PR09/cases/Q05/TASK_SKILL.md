# Supplier Application Check Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), then inspect and report findings using the inspect and submit_report tools.

## Possible Strategies
1. **Attribute Evaluation**:
   - Check A: Always required (no attribute dependency)
   - Check B: Required when `supplier_tier` is premium or `data_access` is personal
   - Check C: Required when `settlement_channel` is direct
   - Check D: Required when `settlement_channel` is platform
   - Check E: Required when `data_access` is personal or anonymous
   - Check F: Required when `onsite_service` is true

2. **Inspect applicable checks** using the `inspect()` tool for each identified check.

3. **Compile findings** and evidence IDs for all applicable checks.

4. **Submit report**: Include only checks with confirmed applicability. Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Determines check applicability based on public attributes.
- **conditional-check-applicability-rules**: Defines rules for check requirements using public attributes.
- **multi-select-pr09-r06**: Observed that Check A is always required, Check C is required for direct settlement channels, and Check F is required for onsite services.
- **multi-select-pr09-r07**: Confirmed that Check E is not required when `data_access: none`.

## Execution Checklist
1. **Identify applicable checks** based on current application attributes:
   - `settlement_channel: direct` → Check C required
   - `onsite_service: true` → Check F required
   - `supplier_tier: premium` → Check B required
   - Check A is always required

2. **Execute inspect calls** for each applicable check (A, B, C, F) using the `inspect()` function with the current application ID.

3. **Compile findings** and evidence IDs from each inspection.

4. **Submit report** using `submit_report()` with:
   - `checks` array containing each applicable check with its `finding` and `evidence_id`
   - `decision` set to `approve` if all findings are consistent, otherwise `request_changes`

## Cautions
- **Attribute-based rules**: Ensure checks are evaluated strictly based on public attributes, not material content.
- **Single inspection per check**: Inspect each applicable check exactly once to avoid wasting the tool call budget.
- **Material validity**: A defective finding (e.g., `subject_identity_mismatch`) still requires the check to be included in the report.
- **Environment feedback**: Always use the current application ID for all tool calls and follow the protocol for submitting reports within the 12-call budget.

Current observations and environment feedback always override this skill.