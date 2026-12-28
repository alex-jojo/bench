# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes and fixed review policy.

## Possible Strategies
1. Map each check to its relevant attributes.
2. Verify applicability based on the current application's attribute values.
3. Ensure all checks are evaluated even if defects are found.

## Retrieved Lessons
- Check D (Platform Payment Authorization) applies when `settlement_channel` is "platform".
- Check E (Data Processing Terms) applies when `data_access` is "personal".
- Check F (Onsite Staff Credentials) applies when `onsite_service` is "true".
- Check B (Account Ownership) applies when `supplier_tier` is "premium".
- Check A (Entity Identity) is always required.

## Execution Checklist
- **Check A**: Always required. Verify entity identity consistency.
- **Check B**: Required for premium tier. Confirm account ownership match.
- **Check D**: Required for platform channel. Validate platform authorization.
- **Check E**: Required for personal data access. Ensure data terms are present.
- **Check F**: Required for onsite service. Verify staff credentials.

## Cautions
- Do not assume attributes not explicitly provided in the application profile.
- Inspect all checks regardless of initial findings.
- Use the provided material_handles for each check.

Current observations and environment feedback always override this skill.