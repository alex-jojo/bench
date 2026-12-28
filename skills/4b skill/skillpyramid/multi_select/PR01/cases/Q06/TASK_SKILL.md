# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) apply to the current supplier application based on its attributes and the organization's fixed review policy.

## Possible Strategies
1. Evaluate each check against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply policy rules derived from the retrieved skills to determine applicability.
3. Include all checks that apply to the current application.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of public attributes (multi-select-pr01-r01, multi-select-pr01-r10).
- **Check B (Account Ownership)**: Required when `supplier_tier` is "standard" (multi-select-pr01-r01, multi-select-pr01-r03).
- **Check C (Direct Settlement Documents)**: Not required when `settlement_channel` is "platform" (multi-select-pr01-r01, multi-select-pr01-r10).
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform" (multi-select-pr01-r01, multi-select-pr01-r03).
- **Check E (Data Processing Terms)**: Not required when `data_access` is "none" (multi-select-pr01-r01, multi-select-pr01-r10).
- **Check F (Onsite Staff Credentials)**: Not required when `onsite_service` is false (multi-select-pr01-r01, multi-select-pr01-r10).

## Execution Checklist
1. **Check A**: Always apply.
2. **Check B**: Apply if `supplier_tier` is "standard".
3. **Check D**: Apply if `settlement_channel` is "platform".
4. **Check C, E, F**: Do not apply based on current attributes.

## Cautions
- Attribute combinations may vary between checks.
- Policy rules must be applied strictly as defined.
- No assumptions about check dependencies.
- Current application attributes override any conflicting rules.

Current observations and environment feedback always override this skill.