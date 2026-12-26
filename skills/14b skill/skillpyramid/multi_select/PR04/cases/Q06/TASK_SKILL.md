# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes and data access.

## Possible Strategies
1. Identify applicable checks based on attributes (settlement_channel, data_access, onsite_service).
2. Inspect each applicable check using the `inspect` function.
3. Compile findings into a report using `submit_report`.

## Retrieved Lessons
- **multi-select-pr04-r20**: Check A (Entity identity) may be always required. Check D (Platform payment authorization) applies when `settlement_channel = platform`.
- **multi-select-pr04-r02**: Check C applies when `settlement_channel = direct` and `settlement_region = overseas`. Check E applies when `data_access != none`.
- **multi-select-pr04-r17**: Check F applies when `onsite_service = true`. Check B may depend on `supplier_tier`.

## Execution Checklist
1. **Inspect Check A (Entity identity)**:
   - Use `inspect(application_id, "A")` to verify entity identity.
   - Note: Check A may be always required based on prior examples.

2. **Inspect Check D (Platform payment authorization)**:
   - Use `inspect(application_id, "D")` since `settlement_channel = platform`.

3. **Submit Report**:
   - Include findings from applicable checks (A and D).
   - If any finding is defective (e.g., `platform_authorization_invalid`), use `request_changes`.
   - Otherwise, use `approve`.

## Cautions
- Do not assume check applicability based on check names; strictly use attribute dependencies.
- Ensure all applicable checks are inspected before submission.
- Check A's applicability is unresolved but may be required based on prior examples.

Current observations and environment feedback always override this skill.