# Supplier Review Check Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate supplier application by inspecting applicable checks and submitting findings. Determine if all checks are consistent (approve) or if any defects require changes (request_changes).

## Possible Strategies
1. Inspect checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply policy constraints: each check depends on at most two attributes.
3. Submit report with findings and evidence IDs.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, no attribute dependency.
- **Check B (Account Ownership)**: Always required, no attribute dependency.
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel = "platform"`.
- **Check C (Direct Settlement Documents)**: Not required (channel is "platform").
- **Check E (Data Processing Terms)**: Not required (data_access = "none").
- **Check F (Onsite Staff Credentials)**: Not required (onsite_service = false).

## Execution Checklist
1. **Inspect Check A**: Always required. Compare applicant's name with credential.
2. **Inspect Check B**: Always required. Compare entity IDs.
3. **Inspect Check D**: Required for `settlement_channel = "platform"`.
4. **Submit Report**: Include checks A, B, D with findings and evidence IDs. Use `approve` if all consistent.

## Cautions
- Only inspect checks explicitly tied to attributes (e.g., Check D for platform channel).
- Always inspect Check A and B as they are always required.
- Do not include untested checks (C, E, F) unless attributes match.
- Use `request_changes` if any check finds a defect.

Current observations and environment feedback always override this skill.