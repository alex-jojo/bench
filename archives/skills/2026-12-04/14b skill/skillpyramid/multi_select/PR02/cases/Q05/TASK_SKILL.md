# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.

## Possible Strategies
1. **Identify Public Attributes**: Extract the application's settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. **Map Checks to Attributes**: Use predefined rules to determine which checks are required based on the attributes (e.g., Check C applies when settlement_channel is direct).
3. **Inspect Required Checks**: For each applicable check, call `inspect(application_id, check_id)` to retrieve findings and evidence IDs.
4. **Submit Report**: Compile findings and evidence IDs for all applicable checks. If any finding is defective, submit `request_changes`; otherwise, submit `approve`.

## Retrieved Lessons
- **supplier-review-check-applicability**: Determine check applicability based on attributes (e.g., Check C applies when settlement_channel is direct).
- **multi-select-pr02-r03**: Handle direct settlement and onsite service checks (Check C for direct channel, Check F for onsite_service = true).
- **multi-select-pr02-r04**: Apply tier and region rules to check requirements (Check A for premium tier).
- **multi-select-pr02-r14**: Confirm Check C applies when settlement_channel is direct, Check F when onsite_service = true.

## Execution Checklist
1. **Check A (Entity Identity)**: Apply when `supplier_tier == "premium"` (based on r04).
2. **Check C (Direct Settlement Documents)**: Apply when `settlement_channel == "direct"` (based on r14).
3. **Check F (Onsite Staff Credentials)**: Apply when `onsite_service == true` (based on r03 and r04).
4. **Inspect each applicable check** using `inspect(application_id, check_id)`.
5. **Compile findings and evidence IDs** from inspections.
6. **Submit report** with all applicable checks and decision (`approve` if all consistent, `request_changes` if any defective).

## Cautions
- **Check A**: Rule based on `supplier_tier == "premium"` is provisional; additional data may refine this.
- **Check C**: Conflicting evidence exists, but current rule applies when `settlement_channel == "direct"`.
- **Check F**: Always apply when `onsite_service == true` regardless of other attributes.
- **Budget Constraints**: Ensure `submit_report` is called within the 12-call limit.

Current observations and environment feedback always override this skill.