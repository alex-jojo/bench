# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on fixed policy and attribute dependencies.

## Possible Strategies
1. Evaluate each check against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability.
2. Inspect applicable checks using the inspect tool.
3. Compile findings and submit a report with decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applicable when `data_access` is "personal" and `supplier_tier` is "premium".
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "premium" and `onsite_service` is "true".
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel` is "platform".
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "personal".
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is "true" and `data_access` is "personal".

## Execution Checklist
1. **Check A**: Inspect if `data_access` is "personal" and `supplier_tier` is "premium".
2. **Check B**: Inspect if `supplier_tier` is "premium" and `onsite_service` is "true".
3. **Check D**: Inspect if `settlement_channel` is "platform".
4. **Check E**: Inspect if `data_access` is "personal".
5. **Check F**: Inspect if `onsite_service` is "true" and `data_access` is "personal".

## Cautions
- Always inspect all applicable checks even if a defect is found.
- Do not assume attributes not explicitly provided.
- Checks are independent and may require multiple attribute combinations.

Current observations and environment feedback always override this skill.