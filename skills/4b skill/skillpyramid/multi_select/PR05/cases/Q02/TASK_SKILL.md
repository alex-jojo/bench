# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier application checks apply based on profile attributes and organizational policy, then submit a report with findings and a decision.

## Possible Strategies
1. Evaluate each check against the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply organizational policy rules for check applicability.
3. Identify which checks are required based on attribute combinations.

## Retrieved Lessons
- **Check C (Direct settlement documents)**: Required when `settlement_channel` is "direct" and `data_access` is "anonymous".
- **Check A (Entity identity)**: Always required when `data_access` is "anonymous" and `supplier_tier` is "premium".
- **Check B (Account ownership)**: Required when `supplier_tier` is "premium" and `settlement_region` is "domestic".
- **Check F (Onsite staff credentials)**: Required when `onsite_service` is "true", but not applicable here as it is "false".
- **Check E (Data processing terms)**: Not required when `data_access` is "anonymous".

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity (applicant's name vs. credential).
2. **Check B**: Required due to `supplier_tier: premium` and `settlement_region: domestic`. Inspect account ownership.
3. **Check C**: Required due to `settlement_channel: direct` and `data_access: anonymous`. Inspect direct settlement documents.
4. **Check D**: Not required as `settlement_channel: direct` (platform-based checks are irrelevant here).
5. **Check E**: Not required as `data_access: anonymous` (personal data access is required for this check).
6. **Check F**: Not required as `onsite_service: false` (on-site services are not provided).

## Cautions
- Policy may differ from intuitive expectations; verify each check's attribute dependencies explicitly.
- Always include all applicable checks in the report, even if defects are found.
- Use `submit_report` after inspecting all applicable checks.

Current observations and environment feedback always override this skill.