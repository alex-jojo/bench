# Supplier Application Review Policy Inference

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) apply to a supplier application based on its profile attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required regardless of attributes.
2. **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"`.
3. **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true`.
4. **Other checks (B, D, E)**: Not required based on current attributes.

## Retrieved Lessons
- **multi-select-pr01-r10**: Check A is always required. Check F is required when `onsite_service = true`. Checks B, C, D, E are not required based on attributes.
- **multi-select-pr01-r03**: Check C is required when `settlement_channel = "direct"`. Check F is required when `onsite_service = true`.

## Execution Checklist
1. **Check A**: Always apply. Inspect entity identity.
2. **Check C**: Apply if `settlement_channel = "direct"`. Inspect direct settlement documents.
3. **Check F**: Apply if `onsite_service = true`. Inspect onsite staff credentials.
4. **Other checks (B, D, E)**: Skip based on attribute conditions.

## Cautions
- Always verify findings from inspections. If any check is defective, request changes.
- Do not assume checks are required unless explicitly tied to public attributes.
- Complete all applicable checks even if defects are found.