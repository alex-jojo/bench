# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the profile attributes.

## Possible Strategies
1. Evaluate each check (A-F) against the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Determine applicability based on attribute combinations.
3. Submit a report with findings and decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (skill multi-select-pr12-r05).
- **Check B (Account Ownership)**: Required when `supplier_tier` is `standard` (skill multi-select-pr12-r05).
- **Check E (Data Processing Terms)**: Required when `data_access` is `personal` (skill multi-select-pr12-r20).
- **Check C (Direct Settlement Documents)**: Not required when `settlement_channel` is `direct` (skill multi-select-pr12-r20).
- **Check D (Platform Payment Authorization)**: Not required when `settlement_channel` is `direct` (skill multi-select-pr12-r20).
- **Check F (Onsite Staff Credentials)**: Not required when `onsite_service` is `false` (skill multi-select-pr12-r15).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Required if `supplier_tier` is `standard`. Inspect account ownership.
3. **Check E**: Required if `data_access` is `personal`. Inspect data processing terms.
4. **Check C**: Not required if `settlement_channel` is `direct`. Skip.
5. **Check D**: Not required if `settlement_channel` is `direct`. Skip.
6. **Check F**: Not required if `onsite_service` is `false`. Skip.

## Cautions
- Checks are attribute-based, not data-based.
- Ensure all checks are evaluated against the five public attributes.
- If any check is defective, use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.