# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and public attributes.

## Possible Strategies
1. Identify applicable checks based on the five public attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with the correct decision.

## Retrieved Lessons
- Check A (Entity Identity) is always required.
- Check D (Platform Payment Authorization) is required when `settlement_channel` is platform.
- Check F (Onsite Staff Credentials) is required when `onsite_service` is true.

## Execution Checklist
1. **Check A**: Always required. Inspect and verify entity identity.
2. **Check D**: Required when `settlement_channel` is platform. Inspect and verify platform payment authorization.
3. **Check F**: Required when `onsite_service` is true. Inspect and verify onsite staff credentials.

## Cautions
- Ensure checks are only inspected if they apply.
- Follow the fixed policy strictly.
- Do not assume checks are required based on attribute names alone.

Current observations and environment feedback always override this skill.