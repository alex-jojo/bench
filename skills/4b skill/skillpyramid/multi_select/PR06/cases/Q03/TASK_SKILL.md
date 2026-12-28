# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks A, B, D, E, F based on attribute conditions.
2. Use trajectory evidence to determine applicability and findings.
3. Submit report with findings and decision (approve/request_changes).

## Retrieved Lessons
- **Check A**: Always required (no attribute dependency).
- **Check B**: Always required (no attribute dependency).
- **Check D**: Applies if `settlement_channel = "platform"`.
- **Check E**: Applies if `data_access = "personal"`.
- **Check F**: Applies if `onsite_service = true`.

## Execution Checklist
1. **Inspect Check A**: Always required. Verify entity identity consistency.
2. **Inspect Check B**: Always required. Verify account ownership consistency.
3. **Inspect Check D**: Required due to `settlement_channel = "platform"`. Verify platform authorization.
4. **Inspect Check E**: Required due to `data_access = "personal"`. Verify data terms.
5. **Inspect Check F**: Required due to `onsite_service = true`. Verify onsite credentials.

## Cautions
- Complete all applicable checks even if defects are found.
- Use current attributes to determine applicability.
- No assumption about missing data validity.
- Submit report with findings and decision based on all checks.