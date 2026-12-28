# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Determine applicable checks (A-F) and submit findings with a decision to approve or request changes.

## Possible Strategies
1. Evaluate each check against the supplier's profile attributes.
2. Inspect applicable checks using the `inspect` tool.
3. Collect findings and evidence for all applicable checks.
4. Submit a report with findings and a decision based on consistency.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable when `data_access` is "personal" and `supplier_tier` is "premium".
- **Check B (Account Ownership)**: Always applicable when `supplier_tier` is "premium".
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel` is "platform" and `data_access` is "personal".
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "personal".
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is "true" and `data_access` is "personal".

## Execution Checklist
1. **Check A**: Inspect if `data_access` is "personal" and `supplier_tier` is "premium".
2. **Check B**: Inspect if `supplier_tier` is "premium".
3. **Check D**: Inspect if `settlement_channel` is "platform" and `data_access` is "personal".
4. **Check E**: Inspect if `data_access` is "personal".
5. **Check F**: Inspect if `onsite_service` is "true" and `data_access` is "personal".

## Cautions
- Ensure all checks are inspected even if defects are found.
- Use only checks relevant to the profile attributes.
- Verify findings match the application's material.
- If any check finds a defect (e.g., inconsistent evidence), use `request_changes`.
- Complete all checks even after finding a defect.