# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application using the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine which checks (A–F) apply and submit a report with findings and decision.

## Possible Strategies
1. Evaluate each check against the five public attributes to determine applicability.
2. Inspect applicable checks using the `inspect` tool.
3. Submit findings and evidence to `submit_report` with the correct decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (no attributes involved).
- **Check B (Account Ownership)**: Always required (no attributes involved).
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel = "platform"`.
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service = true`.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Always required. Inspect account ownership.
3. **Check D**: Required due to `settlement_channel = "platform"`. Inspect platform payment authorization.
4. **Check F**: Required due to `onsite_service = true`. Inspect onsite staff credentials.

## Cautions
- Only inspect checks that meet the attribute conditions.
- Complete all applicable checks even if a defect is found.
- Use `submit_report` with findings and evidence IDs from successful inspections.
- If any check shows a defect (e.g., mismatch), use `request_changes`; otherwise, use `approve`.