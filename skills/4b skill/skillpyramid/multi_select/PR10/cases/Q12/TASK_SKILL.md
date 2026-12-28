# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on applicable checks.

## Possible Strategies
1. Inspect each check (A-F) against the five public attributes to determine applicability.
2. Gather findings and evidence for applicable checks.
3. Submit a report with findings and decision (approve or request_changes).

## Retrieved Lessons
- Check A (Entity Identity) is always required.
- Check B (Account Ownership) is always required.
- Check D (Platform Payment Authorization) is required when `settlement_channel` is "platform".
- Check F (Onsite Staff Credentials) is required when `onsite_service` is true.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Always required. Inspect account ownership.
3. **Check D**: Required due to `settlement_channel` = "platform".
4. **Check F**: Required due to `onsite_service` = true.

## Cautions
- Complete all applicable checks even if defects are found.
- Use available tool calls efficiently.
- Ensure checks are inspected in any order.
- Submit the report with findings and decision based on all applicable checks.

Current observations and environment feedback always override this skill.