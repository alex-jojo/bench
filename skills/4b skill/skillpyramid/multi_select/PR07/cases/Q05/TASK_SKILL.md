# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Apply checks (A–F) based on these attributes and submit findings with a decision.

## Possible Strategies
1. **Identify applicable checks** based on the five public attributes.
2. **Inspect each applicable check** using the `inspect` tool.
3. **Submit a report** with findings and evidence IDs, using `submit_report`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required when `data_access` is "none" (applies here).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct" and `settlement_region` is "overseas" (applies here).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true" (applies here).
- **Check B (Account Ownership)**: Not applicable here due to `supplier_tier` being "premium" (not "standard").
- **Check D (Platform Payment Authorization)**: Not applicable here due to `settlement_channel` being "direct" (not "platform").
- **Check E (Data Processing Terms)**: Not applicable here due to `data_access` being "none" (not "personal").

## Execution Checklist
1. **Inspect Check A**: Verify entity identity (applicant name vs. credential).
2. **Inspect Check C**: Validate direct settlement documents (validity, issuer verification).
3. **Inspect Check F**: Confirm onsite staff credentials (employer, validity).

## Cautions
- Only inspect checks based on the five public attributes.
- Complete all applicable checks even if defects are found.
- Use `submit_report` only after inspecting all applicable checks.
- Ensure findings align with the policy's Boolean function of at most two attributes.

Current observations and environment feedback always override this skill.