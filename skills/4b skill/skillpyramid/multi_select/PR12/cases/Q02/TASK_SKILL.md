# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks and findings.

## Possible Strategies
1. Inspect checks based on public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Apply checks A, B, D, E if their attributes match the application’s values.
3. Submit a report with findings and evidence IDs for all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required if `supplier_tier` is `premium`.
- **Check E (Data Processing Terms)**: Required if `data_access` is `anonymous`.
- **Check B (Account Ownership)**: Required if `onsite_service` is `true` and `supplier_tier` is `premium`.
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel` is `platform` and `data_access` is `anonymous`.
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service` is `true`.

## Execution Checklist
1. **Check A**: Inspect if `supplier_tier` is `premium` (applicable).
2. **Check E**: Inspect if `data_access` is `anonymous` (applicable).
3. **Check B**: Skip if `onsite_service` is `false`.
4. **Check D**: Skip if `settlement_channel` is `direct`.
5. **Check F**: Skip if `onsite_service` is `false`.

## Cautions
- **Check A**: Policy states checks depend on public attributes, but this check may involve non-public data (e.g., name).
- **Check F**: No evidence in the trajectory to infer its applicability.
- **Check C**: Not applicable if `settlement_channel` is `direct`.

Current observations and environment feedback always override this skill.