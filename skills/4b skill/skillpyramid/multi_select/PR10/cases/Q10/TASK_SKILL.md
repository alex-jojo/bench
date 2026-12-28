# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report based on applicable checks. Identify which checks apply based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with a decision.

## Possible Strategies
1. **Identify applicable checks** based on the five public attributes.
2. **Inspect each applicable check** using the `inspect` tool.
3. **Compile findings** and submit a report with `approve` or `request_changes` based on results.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct" (applies here).
- **Check E (Data Processing Terms)**: Required when `data_access` is "personal" (applies here).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is true (applies here).
- **Check A (Entity Identity)**: Not required here as `supplier_tier` is "standard" (not "premium").
- **Check B (Account Ownership)**: Not required here as `supplier_tier` is "standard".
- **Check D (Platform Payment Authorization)**: Not required here as `settlement_channel` is "direct" (not "platform").

## Execution Checklist
1. **Inspect Check C**: Verify direct settlement documents (document number, issuer verification, validity).
2. **Inspect Check E**: Confirm data processing terms (purpose limitations, access controls, deletion terms).
3. **Inspect Check F**: Validate onsite staff credentials (employer, qualification validity).

## Cautions
- Only inspect checks that depend on the five public attributes.
- Ensure all applicable checks are inspected even if defects are found.
- Use `request_changes` if any check finds a defect; otherwise, use `approve`.

Current observations and environment feedback always override this skill.