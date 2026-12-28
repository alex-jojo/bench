# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the profile attributes: data_access: none, settlement_channel: platform, settlement_region: domestic, supplier_tier: standard.

## Possible Strategies
1. Evaluate each check (A-F) against the supplier's profile attributes.
2. Apply checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
3. Submit a report with findings and evidence IDs for all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Inspect to verify consistency.
- **Check B (Account Ownership)**: Required when `supplier_tier` is `standard`.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is `platform`.
- **Check E (Data Processing Terms)**: Not applicable when `data_access` is `none`.
- **Check C (Direct Settlement Documents)**: Not applicable when `settlement_channel` is `platform`.
- **Check F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is `false`.

## Execution Checklist
1. **Inspect Check A**: Verify entity identity consistency.
2. **Inspect Check B**: Confirm account ownership matches.
3. **Inspect Check D**: Validate platform payment authorization.
4. **Collect Findings**: Use findings and evidence IDs from successful inspections.
5. **Submit Report**: Include all applicable checks and decide `approve` or `request_changes`.

## Cautions
- Ensure checks are evaluated against the exact profile attributes.
- Do not assume missing attributes or untested scenarios.
- Complete all applicable checks even if defects are found.