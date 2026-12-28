# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes and submit findings with a decision.

## Possible Strategies
1. Inspect checks based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Apply checks when their conditions match the application's profile.
3. Submit findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check B (Account Ownership)**: Required when `onsite_service` is true and `supplier_tier` is standard.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is platform.
- **Check E (Data Processing Terms)**: Required when `data_access` is anonymous.
- **Check A (Entity Identity)**: Always required regardless of attributes.
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is true.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Required if `onsite_service` is true and `supplier_tier` is standard.
3. **Check D**: Required if `settlement_channel` is platform.
4. **Check E**: Required if `data_access` is anonymous.
5. **Check F**: Required if `onsite_service` is true.

## Cautions
- Only inspect checks dependent on at most two attributes.
- Do not assume missing attributes affect applicability.
- Complete all applicable checks even if defects are found.

Current observations and environment feedback always override this skill.