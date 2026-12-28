# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability rules and submit findings via `submit_report`.

## Possible Strategies
1. **Identify applicable checks** based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Inspect applicable checks** using `inspect(application_id, check_id)`.
3. **Submit findings** with `submit_report(application_id, report)`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (no attribute dependencies).
- **Check B (Account Ownership)**: Always required (no attribute dependencies).
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel = "platform"`.
- **Check C (Direct Settlement Documents)**: Not applicable (`data_access = "none"`).
- **Check E (Data Processing Terms)**: Not applicable (`data_access = "none"`).
- **Check F (Onsite Staff Credentials)**: Not applicable (`onsite_service = false`).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Always required. Inspect account ownership.
3. **Check D**: Required due to `settlement_channel = "platform"`. Inspect platform payment authorization.
4. **Compile findings**: Use `finding` and `evidence_id` from successful inspections.
5. **Submit report**: Include applicable checks (A, B, D). Use `approve` if all checks are consistent, `request_changes` if any finding is defective.

## Cautions
- Attribute values may override check applicability; always verify findings with `inspect`.
- Uninspected checks (e.g., C, E, F) are not labeled.
- Complete all applicable checks even if a defect is found.

Current observations and environment feedback always override this skill.