# Supplier Application Review Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications and submit a report with applicable checks, findings, and a decision based on fixed review policies.

## Possible Strategies
1. Evaluate each check against up to two attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect all applicable checks for consistency.
3. Compile findings into a report and decide to approve or request changes.

## Retrieved Lessons
- Check A (Entity Identity) is always required regardless of attributes.
- Check C (Direct Settlement Documents) is required when `settlement_channel = "direct"`.
- Check E (Data Processing Terms) is required when `data_access = "personal"`.
- Check B (Account Ownership) is required when `supplier_tier = "standard"`.
- Check F (Onsite Staff Credentials) is not required when `onsite_service = false`.

## Execution Checklist
1. **Check A**: Always required. Inspect and verify entity identity consistency.
2. **Check B**: Required for `supplier_tier = "standard"`. Inspect account ownership.
3. **Check C**: Required for `settlement_channel = "direct"`. Inspect direct settlement documents.
4. **Check E**: Required for `data_access = "personal"`. Inspect data processing terms.
5. **Check F**: Not required for `onsite_service = false`. Skip.

## Cautions
- Policy is fixed across applications; all checks must be inspected even if defects are found.
- Unresolved cases (e.g., Check D) require further evidence.
- Always include all applicable checks, even if defects are found.

Current observations and environment feedback always override this skill.