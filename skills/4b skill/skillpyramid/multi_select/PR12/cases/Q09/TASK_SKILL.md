# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine applicable checks and submit findings.

## Possible Strategies
1. Identify applicable checks based on public attributes.
2. Inspect applicable checks using the `inspect` tool.
3. Submit a report with findings and decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required regardless of attributes (multi-select-pr12-r14).
- **Check B (Account Ownership)**: Required if `supplier_tier == "standard"` (multi-select-pr12-r14).
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"` (multi-select-pr12-r12).
- **Check E (Data Processing Terms)**: Required if `data_access != "none"` (multi-select-pr12-r05).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Required due to `supplier_tier: standard`. Inspect account ownership.
3. **Check D**: Required due to `settlement_channel: platform`. Inspect platform payment authorization.
4. **Check E**: Required due to `data_access: personal`. Inspect data processing terms.
5. **Check C**: Not required as `settlement_channel: platform` (not direct).
6. **Check F**: Not required as `onsite_service: false`.

## Cautions
- Only inspect checks based on public attributes.
- Ensure all applicable checks are inspected even if defects are found.
- Use `request_changes` if any check returns a defective finding.

Current observations and environment feedback always override this skill.