# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the application's attributes.

## Possible Strategies
1. Inspect each check (A-F) against the application's attributes.
2. Determine if any findings are defective.
3. Submit a report with findings and decision.

## Retrieved Lessons
- **Check B (Account ownership)**: Always required, regardless of attributes.
- **Check D (Platform payment authorization)**: Required when `settlement_channel` is `platform`.
- **Check F (Onsite staff credentials)**: Required when `onsite_service` is `true`.

## Execution Checklist
1. **Check B**: Always required. Inspect and verify account ownership.
2. **Check D**: Required due to `settlement_channel: platform`. Inspect platform payment authorization.
3. **Check F**: Required due to `onsite_service: true`. Inspect onsite staff credentials.

## Cautions
- Ensure checks are evaluated based on the five attributes, not external data.
- Inspect all applicable checks even if defects are found.
- No evidence confirms applicability for checks C, E, or A in this scenario.

Current observations and environment feedback always override this skill.