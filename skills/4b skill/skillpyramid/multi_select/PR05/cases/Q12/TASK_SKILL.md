# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining which checks apply based on profile attributes and organizational policy, then submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on public attributes: `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Apply rules from retrieved skills to determine check applicability.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true".
- **Check A (Entity Identity)**: Always required, though not tied to any attribute in this trajectory.

## Execution Checklist
1. **Inspect Check A**: Always required. Verify entity identity consistency.
2. **Inspect Check D**: Required due to `settlement_channel` = "platform". Verify platform payment authorization.
3. **Inspect Check F**: Required due to `onsite_service` = "true". Verify onsite staff credentials.
4. **Submit Report**: Include findings from all applicable checks. Use `request_changes` if any check returns defective material.

## Cautions
- **Check A**: No public attributes are tied to its applicability, but it is always required based on trajectory evidence.
- **Check D**: Only applies when `settlement_channel` is "platform".
- **Check F**: Only applies when `onsite_service` is "true".
- **Unresolved Cases**: Check B and E may require further evidence or policy clarification.

Current observations and environment feedback always override this skill.