# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on applicable checks.

## Possible Strategies
1. Identify applicable checks based on the five public attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Inspect first.
- **Check B (Account Ownership)**: Always required. Inspect second.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is `platform`.
- **Check E (Data Processing Terms)**: Required when `data_access` is `personal`.

## Execution Checklist
1. **Check A**: Always required. Use `inspect("P1", "A")`.
2. **Check B**: Always required. Use `inspect("P1", "B")`.
3. **Check D**: Required due to `settlement_channel = platform`. Use `inspect("P1", "D")`.
4. **Check E**: Required due to `data_access = personal`. Use `inspect("P1", "E")`.

## Cautions
- Only inspect checks that match the current attributes.
- If any check finds a defect, use `request_changes`.
- Ensure all applicable checks are included in the report.

Current observations and environment feedback always override this skill.