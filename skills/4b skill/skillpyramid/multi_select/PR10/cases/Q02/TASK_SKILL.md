# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the applicability of checks (A-F) derived from the application's attributes.

## Possible Strategies
1. Inspect each check (A-F) against the application's attributes to determine applicability.
2. Submit a report with findings and decision based on inspected checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applicable when `data_access` is "anonymous" and `supplier_tier` is "premium".
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "premium".
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct".
- **Check D (Platform Payment Authorization)**: Not applicable when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Not applicable when `data_access` is "anonymous".
- **Check F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is "false".

## Execution Checklist
1. **Check A**: Inspect using `inspect("A")` with `application_id="P1"`.
2. **Check B**: Inspect using `inspect("B")` with `application_id="P1"`.
3. **Check C**: Inspect using `inspect("C")` with `application_id="P1"`.
4. **Check D**: Skip (inapplicable).
5. **Check E**: Skip (inapplicable).
6. **Check F**: Skip (inapplicable).

## Cautions
- Always inspect all checks even if defects are found.
- Use `request_changes` if any check is defective.
- The applicability of checks depends on the specific attributes of the application.

Current observations and environment feedback always override this skill.