# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report with applicable checks, findings, and a decision based on the organization's fixed review policy.

## Possible Strategies
1. Inspect each check (A-F) to determine applicability based on the five public attributes.
2. Verify findings against the application's attributes.
3. Submit a report with applicable checks and decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Inspect and find consistent results.
- **Check B (Account Ownership)**: Always required, regardless of attributes. Inspect and find consistent results.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"`. Inspect and find consistent results.
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true`. Inspect and find consistent results.
- **Checks D and E**: Not applicable based on current attributes.

## Execution Checklist
1. **Inspect Check A**: Always required. Use `inspect("P1", "A")` and verify consistent findings (evidence_id: M1).
2. **Inspect Check B**: Always required. Use `inspect("P1", "B")` and verify consistent findings (evidence_id: M2).
3. **Inspect Check C**: Required for `settlement_channel = "direct"`. Use `inspect("P1", "C")` and verify consistent findings (evidence_id: M3).
4. **Inspect Check F**: Required for `onsite_service = true`. Use `inspect("P1", "F")` and verify consistent findings (evidence_id: M6).
5. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` as all checks are consistent.

## Cautions
- Ensure all checks are evaluated even if defects are found.
- Do not assume attribute combinations beyond the policy's defined rules.
- Use the provided `inspect` and `submit_report` functions as per the action space.