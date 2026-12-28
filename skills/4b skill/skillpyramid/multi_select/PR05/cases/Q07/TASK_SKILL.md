# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the supplier's profile attributes.

## Possible Strategies
1. Evaluate each check against the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply checks that depend on at most two attributes.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct" (applies here).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true" (applies here).
- **Check A (Entity Identity)**: Always required regardless of attributes (applies here).
- **Check B (Account Ownership)**: Not applicable here (supplier_tier is "standard", not "premium").
- **Check D (Platform Payment Authorization)**: Not applicable here (settlement_channel is "direct", not "platform").
- **Check E (Data Processing Terms)**: Not applicable here (data_access is "none", not "personal").

## Execution Checklist
1. **Inspect Check A**: Verify entity identity (applicant name matches credential).
2. **Inspect Check C**: Validate direct settlement documents (document number, issuer verification, validity).
3. **Inspect Check F**: Confirm onsite staff credentials (employer match, qualification validity).
4. **Submit Report**: Include findings from applicable checks and decide to approve or request changes.

## Cautions
- Only apply checks that depend on at most two public attributes.
- Unresolved cases (e.g., Check B) are not applicable here due to attribute mismatches.
- Ensure all applicable checks are inspected even if defects are found.
- Use the `submit_report` tool with findings and decision after completing all checks.