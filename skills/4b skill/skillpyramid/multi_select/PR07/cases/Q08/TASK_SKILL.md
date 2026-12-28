# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and public attributes.

## Possible Strategies
1. Evaluate each check (A-F) against the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Apply checks based on the fixed policy, which requires at most two attributes per check.
3. Inspect all applicable checks regardless of initial findings.
4. Submit a report with findings and decision after completing all checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required when `data_access` is "personal" and `supplier_tier` is "premium" (multi-select-pr07-r15).
- **Check B (Account Ownership)**: Always required when `supplier_tier` is "premium" (multi-select-pr07-r12).
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform" and `data_access` is "personal" (multi-select-pr07-r12).
- **Check E (Data Processing Terms)**: Required when `data_access` is "personal" (multi-select-pr07-r15).

## Execution Checklist
1. **Check A**: Inspect entity identity (apply when `data_access` is "personal" and `supplier_tier` is "premium").
2. **Check B**: Inspect account ownership (apply when `supplier_tier` is "premium").
3. **Check D**: Inspect platform payment authorization (apply when `settlement_channel` is "platform" and `data_access` is "personal").
4. **Check E**: Inspect data processing terms (apply when `data_access` is "personal").

## Cautions
- Ensure checks are inspected in any order, even after defects.
- Avoid assuming checks are required based on attribute names alone.
- Verify applicability based on the fixed policy and public attributes.
- Submit the report with findings and decision after completing all checks.