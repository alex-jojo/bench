# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and public attributes.

## Possible Strategies
1. **Evaluate each check against the supplier's profile attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability.
2. **Inspect applicable checks** using the `inspect` tool.
3. **Compile findings** and submit a report with findings and evidence IDs for all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes (e.g., supplier_tier, data_access).
- **Check B (Account Ownership)**: Required when `supplier_tier` is "standard".
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Required when `data_access` is not "none".
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".

## Execution Checklist
1. **Check A**: Always required. Inspect regardless of attributes.
2. **Check B**: Required if `supplier_tier` is "standard".
3. **Check C**: Required if `settlement_channel` is "direct".
4. **Check D**: Required if `settlement_channel` is "platform".
5. **Check E**: Required if `data_access` is not "none".
6. **Check F**: Required if `onsite_service` is "true".

## Cautions
- Ensure checks are only performed if they depend on up to two attributes.
- Avoid redundant inspections.
- Use provided tool calls for verification.
- If any check returns a defective finding (e.g., "subject_identity_mismatch"), use `request_changes`.
- Complete all applicable checks even if defects are found.

Current observations and environment feedback always override this skill.