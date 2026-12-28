# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Identify applicable checks and decide whether to approve or request changes.

## Possible Strategies
1. Evaluate each check against the five public attributes to determine applicability.
2. Use the organizational policy that checks are Boolean functions of at most two attributes.
3. Inspect all applicable checks and compile findings.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
- **Check C**: Not required as `settlement_channel` is "platform" (not "direct").
- **Check E**: Not required as `data_access` is "none".
- **Check F**: Not required as `onsite_service` is false.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check D**: Required due to `settlement_channel` = "platform". Inspect platform payment authorization.
3. Submit findings for all applicable checks.

## Cautions
- Avoid assuming checks are required based on attribute names alone; rely on policy-defined conditions.
- If any check is defective, continue inspecting other applicable checks and use `request_changes`.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.