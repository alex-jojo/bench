# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Identify applicable checks** based on attribute combinations.
2. **Inspect each applicable check** using the `inspect` tool.
3. **Compile findings** and evidence from successful inspections.
4. **Submit a report** with findings and a decision (approve/request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes.
- **Check B (Account Ownership)**: Always required, regardless of attributes.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct".
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".

## Execution Checklist
1. **Inspect Check A**: Always required. Use `inspect("P1", "A")`.
2. **Inspect Check B**: Always required. Use `inspect("P1", "B")`.
3. **Inspect Check C**: Required when `settlement_channel` is "direct". Use `inspect("P1", "C")`.
4. **Inspect Check F**: Required when `onsite_service` is "true". Use `inspect("P1", "F")`.
5. **Submit Report**: Include findings from all applicable checks and decide based on consistency.

## Cautions
- Do not assume checks are required based on attribute names.
- Verify each check's conditions against the five attributes.
- Use the provided tool calls strictly.
- Complete all applicable checks even if defects are found.

Current observations and environment feedback always override this skill.