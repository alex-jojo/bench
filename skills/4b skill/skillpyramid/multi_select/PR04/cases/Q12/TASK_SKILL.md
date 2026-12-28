# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with applicable checks, findings, and decision based on the application's attributes.

## Possible Strategies
1. Evaluate each check against the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability.
2. Use the fixed review policy to decide which checks apply based on the current application's profile.
3. Submit a report with findings and evidence IDs for applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Confirm applicant name matches credential name.
- **Check B (Account Ownership)**: Always required. Confirm account owner's entity ID matches applicant's.
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is "platform".
- **Check E (Data Processing Terms)**: Not required here as data_access is "none".
- **Check C (Direct Settlement Documents)**: Not required as settlement_channel is "platform".
- **Check F (Onsite Staff Credentials)**: Not required as onsite_service is "true" but no evidence links it to this check.

## Execution Checklist
1. **Inspect Check A**: Confirm applicant name matches credential name. Use `inspect("P1", "A")`.
2. **Inspect Check B**: Confirm account owner's entity ID matches applicant's. Use `inspect("P1", "B")`.
3. **Inspect Check D**: Confirm platform payment authorization is valid. Use `inspect("P1", "D")`.
4. **Submit Report**: Include findings from checks A, B, and D. Use `submit_report("P1", {checks: [...], decision: "approve"})`.

## Cautions
- Ensure checks are evaluated based on the five attributes, not on IDs or material quality.
- Use the fixed review policy across all applications.
- If any check finds a defect, use `request_changes`. Otherwise, approve.