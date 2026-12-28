# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes and policy rules.

## Possible Strategies
1. Map each check to relevant attributes.
2. Apply policy rules for check applicability.
3. Identify required checks based on attribute combinations.

## Retrieved Lessons
- **Check A**: Always required when `data_access = "anonymous"`.
- **Check B**: Required when `supplier_tier = "premium"`.
- **Check C**: Required when `settlement_channel = "direct"`.
- **Check D**: Not required when `settlement_channel = "direct"`.
- **Check E**: Not required when `data_access = "anonymous"`.
- **Check F**: Not required when `onsite_service = "false"`.

## Execution Checklist
1. **Check A**: Inspect entity identity (data_access: anonymous).
2. **Check B**: Inspect account ownership (supplier_tier: premium).
3. **Check C**: Inspect direct settlement documents (settlement_channel: direct).

## Cautions
- Attribute values not explicitly provided may require assumption, but policy mandates checks are based on up to two attributes.
- Defective findings (e.g., identity mismatch) require `request_changes`.

Current observations and environment feedback always override this skill.