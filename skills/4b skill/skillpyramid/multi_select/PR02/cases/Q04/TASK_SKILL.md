# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on applicable checks.

## Possible Strategies
1. Evaluate each check against the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Use the `inspect` tool for applicable checks.
3. Submit a report with findings and decision based on results.

## Retrieved Lessons
- **Check A (Entity Identity)**: Required when `supplier_tier = "standard"` (applies here).
- **Check B (Account Ownership)**: Required when `supplier_tier = "standard"` (applies here).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"` (applies here).
- **Check E (Data Processing Terms)**: Required when `data_access = "personal"` (applies here).
- **Check D (Platform Payment Authorization)**: Not required (settlement_channel is "direct", not "platform").
- **Check F (Onsite Staff Credentials)**: Not required (supplier_tier is "standard", not "premium"; onsite_service is false).

## Execution Checklist
1. **Inspect Check A**: Verify entity identity match (supplier_tier = "standard").
2. **Inspect Check B**: Verify account ownership consistency (supplier_tier = "standard").
3. **Inspect Check C**: Verify direct settlement documents (settlement_channel = "direct").
4. **Inspect Check E**: Verify data processing terms (data_access = "personal").
5. **Submit Report**: Include findings from applicable checks (A, B, C, E) and decide based on results.

## Cautions
- Ensure checks are evaluated against the correct attributes.
- Avoid assuming checks are required beyond policy-defined conditions.
- If any check shows inconsistency (e.g., defective material), request changes and include the defective check in the report.

Current observations and environment feedback always override this skill.