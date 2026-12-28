# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with applicable checks based on the given attributes.

## Possible Strategies
1. Determine which checks (A-F) apply based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. For each applicable check, call the `inspect` function to retrieve findings and evidence.
3. Collect findings and evidence for all applicable checks.
4. Submit the report with the correct decision (approve or request_changes) based on the findings.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable, regardless of attributes (based on trajectory R09).
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "premium" and `settlement_region` is "domestic".
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "anonymous".
- **Check F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is "false".

## Execution Checklist
1. **Check A**: Always required. Call `inspect("P1", "A")` to verify entity identity.
2. **Check B**: Required due to `supplier_tier: premium` and `settlement_region: domestic`. Call `inspect("P1", "B")`.
3. **Check C**: Required due to `settlement_channel: direct`. Call `inspect("P1", "C")`.
4. **Check E**: Required due to `data_access: anonymous`. Call `inspect("P1", "E")`.
5. **Check D**: Not applicable due to `settlement_channel: direct`.
6. **Check F**: Not applicable due to `onsite_service: false`.

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use `submit_report` only after completing all checks.
- If any check returns a defective finding (e.g., `data_terms_missing`), use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.