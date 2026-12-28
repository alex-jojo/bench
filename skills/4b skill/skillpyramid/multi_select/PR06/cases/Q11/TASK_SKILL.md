# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on applicable checks.

## Possible Strategies
1. Inspect checks A, B, C as they are always/conditionally required.
2. Use findings from inspect calls to determine if any checks are defective.
3. Submit a report with findings and decision based on consistency.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, no attribute dependency.
- **Check B (Account Ownership)**: Always required, no attribute dependency.
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"`.
- **Check D (Platform Payment Authorization)**: Not required here (channel is direct).
- **Check E (Data Processing Terms)**: Not required here (data_access is anonymous, not personal).
- **Check F (Onsite Staff Credentials)**: Not required here (onsite_service is false).

## Execution Checklist
1. **Inspect Check A**: Always required. Use `inspect("P1", "A")`.
2. **Inspect Check B**: Always required. Use `inspect("P1", "B")`.
3. **Inspect Check C**: Required due to `settlement_channel = "direct"`. Use `inspect("P1", "C")`.
4. **Submit Report**: Include findings from A, B, C. Use `request_changes` if any check is defective; otherwise, `approve`.

## Cautions
- Ensure checks are only performed if they apply based on attributes.
- Complete all applicable checks even if defects are found.
- Use evidence from inspect calls for findings.
- Current observations and environment feedback always override this skill.