# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with applicable checks, findings, and a decision based on the application's profile attributes.

## Possible Strategies
1. Inspect checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. Apply checks that depend on at most two attributes as per organizational policy.
3. Submit a report with findings and evidence IDs for all applicable checks, using `request_changes` if any check is defective.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Inspect if name mismatch is found.
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel` is platform.
- **Check E (Data Processing Terms)**: Required if `data_access` is personal.
- **Check B (Account Ownership)**: Required if `onsite_service` is true.
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service` is true.

## Execution Checklist
1. **Inspect Check A**: Always required. Verify entity identity consistency.
2. **Inspect Check D**: Required if `settlement_channel` is platform. Validate platform payment authorization.
3. **Inspect Check E**: Required if `data_access` is personal. Confirm data processing terms are present.
4. **Inspect Check B**: Required if `onsite_service` is true. Compare account ownership.
5. **Inspect Check F**: Required if `onsite_service` is true. Verify onsite staff credentials.

## Cautions
- **Check A**: Always required, but findings may be defective (e.g., name mismatch).
- **Check B/F**: Only required if `onsite_service` is true. If false, skip.
- **Check D/E**: Required based on `settlement_channel` and `data_access` attributes.
- **Check C**: Not required if `settlement_channel` is platform.
- **Policy Consistency**: Always complete remaining checks even after finding defects. Use `request_changes` if any check is defective.

Current observations and environment feedback always override this skill.