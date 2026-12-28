# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application to identify applicable checks based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required regardless of attributes.
2. **Check B (Account Ownership)**: Required when `supplier_tier` is "premium".
3. **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct".
4. **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".
5. **Check D (Platform Payment Authorization)**: Not required when `settlement_channel` is "direct".
6. **Check E (Data Processing Terms)**: Not required when `data_access` is "anonymous".

## Retrieved Lessons
- **Check A**: Always required (evidenced by consistent findings in trajectory R14).
- **Check B**: Required for premium-tier suppliers (evidenced by consistent findings in trajectory R04).
- **Check C**: Required for direct settlement channels (evidenced by consistent findings in trajectory R08).
- **Check F**: Required for onsite services (evidenced by invalid findings in trajectory R10).
- **Check D/E**: Not required for direct channels/anonymous data (evidenced by inapplicability in trajectory R14).

## Execution Checklist
1. **Check A**: Inspect entity identity (always required).
2. **Check B**: Inspect account ownership if `supplier_tier` is "premium".
3. **Check C**: Inspect direct settlement documents if `settlement_channel` is "direct".
4. **Check F**: Inspect onsite staff credentials if `onsite_service` is "true".
5. **Check D/E**: Skip if `settlement_channel` is "direct" or `data_access` is "anonymous".

## Cautions
- Complete all applicable checks even if defects are found.
- Use `submit_report` only after inspecting all applicable checks.
- Verify findings against the provided evidence IDs and policy rules.

Current observations and environment feedback always override this skill.