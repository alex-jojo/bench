# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Check A (Entity Identity)**: Always apply if `data_access = "anonymous"`.
2. **Check D (Platform Payment Authorization)**: Apply if `settlement_channel = "platform"`.
3. **Check F (Onsite Staff Credentials)**: Apply if `onsite_service = true`.

## Retrieved Lessons
- **Check A**: Always applicable when `data_access = "anonymous"` (confirmed in trajectory R09).
- **Check D**: Applicable when `settlement_channel = "platform"` (confirmed in trajectory R09).
- **Check F**: Always applicable when `onsite_service = true` (confirmed in trajectory R09).

## Execution Checklist
1. **Check A**: Inspect entity identity. Evidence: Applicant name matches credential (consistent).
2. **Check D**: Inspect platform payment authorization. Evidence: Authorization entity matches, signature verified (consistent).
3. **Check F**: Inspect onsite staff credentials. Evidence: Employer matches but qualification invalid (onsite_qualification_invalid).

## Cautions
- **Check B** and **Check E** are not applicable in this case due to attribute mismatches (`supplier_tier = "standard"` and `data_access = "anonymous"`).
- **Check C** is not applicable because `settlement_channel = "platform"` (not "direct").
- Always ensure checks depend on at most two attributes as per the fixed policy.

Current observations and environment feedback always override this skill.