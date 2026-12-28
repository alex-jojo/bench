# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy, applying checks relevant to the application's attributes.

## Possible Strategies
1. Evaluate each check against the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect applicable checks and compile findings.
3. Submit a report with findings and a decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes.
- **Check B (Account Ownership)**: Required when `supplier_tier` is "standard".
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".

## Execution Checklist
1. **Check A**: Always required. Inspect and verify entity identity.
2. **Check B**: Required for "standard" tier. Inspect account ownership.
3. **Check D**: Required for "platform" channel. Inspect platform payment authorization.
4. **Check F**: Required for "true" onsite service. Inspect onsite staff credentials.

## Cautions
- Ensure checks are based on explicit attribute combinations, not inferred IDs or names.
- Prioritize checks related to platform payments, data access, and onsite services.
- If any check finds a defect, use "request_changes"; otherwise, "approve".

Current observations and environment feedback always override this skill.