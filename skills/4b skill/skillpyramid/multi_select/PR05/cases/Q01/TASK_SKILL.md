# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application using the provided attributes and submit a report with findings and decision.

## Possible Strategies
1. Evaluate each check (A-F) against the supplier's profile attributes.
2. Inspect applicable checks and collect findings.
3. Submit a report with findings and decision.

## Retrieved Lessons
- Check A (Entity Identity) is always required.
- Check D (Platform Payment Authorization) is required when `settlement_channel` is "platform".
- Check F (Onsite Staff Credentials) is required when `onsite_service` is "true".
- Check B (Account Ownership) is not required when `supplier_tier` is "standard".
- Check C (Direct Settlement Documents) is not required when `settlement_channel` is "platform".
- Check E (Data Processing Terms) is not required when `data_access` is "anonymous".

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check D**: Required due to `settlement_channel: platform`. Inspect platform payment authorization.
3. **Check F**: Required due to `onsite_service: true`. Inspect onsite staff credentials.

## Cautions
- Ensure checks are evaluated against the correct attributes.
- Avoid missing required checks.
- Verify evidence IDs from inspect calls.
- Unresolved cases (e.g., Check B) may require additional evidence.

Current observations and environment feedback always override this skill.