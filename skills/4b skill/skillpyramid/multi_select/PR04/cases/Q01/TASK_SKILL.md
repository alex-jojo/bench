# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and profile attributes.

## Possible Strategies
1. Identify checks applicable based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect all applicable checks using the `inspect` tool.
3. Submit a report with findings and evidence IDs, using `approve` if all checks are consistent or `request_changes` if any finding is defective.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Applicable regardless of attributes.
- **Check B (Account Ownership)**: Always required. Applicable regardless of attributes.
- **Check E (Data Processing Terms)**: Required when `data_access` is "anonymous".
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".

## Execution Checklist
1. **Check A**: Always required. Inspect to verify entity identity consistency.
2. **Check B**: Always required. Inspect to verify account ownership consistency.
3. **Check E**: Required due to `data_access` = "anonymous". Inspect to verify data processing terms.
4. **Check D**: Required due to `settlement_channel` = "platform". Inspect to verify platform payment authorization.
5. **Check F**: Required due to `onsite_service` = "true". Inspect to verify onsite staff credentials.

## Cautions
- Only inspect checks that apply based on the current profile attributes.
- If any check finds a defect (e.g., inconsistent findings), use `request_changes`.
- Ensure all applicable checks are included in the report.