# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on applicability rules derived from the application's attributes.

## Possible Strategies
1. Inspect checks A, B, D, E based on the application's attributes.
2. Use the retrieved lessons to determine applicability.
3. Submit a report with findings and decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Inspect first.
- **Check B (Account Ownership)**: Always required. Inspect second.
- **Check E (Data Processing Terms)**: Required when `data_access` is personal.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is platform.

## Execution Checklist
1. **Inspect Check A**: Verify entity identity consistency. Use `inspect("P1", "A")`.
2. **Inspect Check B**: Verify account ownership consistency. Use `inspect("P1", "B")`.
3. **Inspect Check D**: Verify platform payment authorization. Use `inspect("P1", "D")`.
4. **Inspect Check E**: Verify data processing terms. Use `inspect("P1", "E")`.

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Do not assume checks are required based on names; follow policy of checking against attributes only.
- Use the findings from successful inspections to determine the decision.