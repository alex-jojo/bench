# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application using profile attributes to identify applicable checks (A-F), inspect each, and submit a report with findings and decision.

## Possible Strategies
1. Identify applicable checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with `submit_report`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (multi-select-pr01-r10, r13, r16).
- **Check B (Account Ownership)**: Required when `supplier_tier` is "premium" (multi-select-pr01-r10, r13).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct" (multi-select-pr01-r10, r13, r16).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is true (multi-select-pr01-r10, r13, r16).
- **Check D (Platform Payment Authorization)**: Not required when `settlement_channel` is "direct" (multi-select-pr01-r10, r16).
- **Check E (Data Processing Terms)**: Not required when `data_access` is "none" (multi-select-pr01-r10, r16).

## Execution Checklist
1. **Check A**: Always inspect (reward 1) regardless of attributes.
2. **Check B**: Inspect if `supplier_tier` is "premium".
3. **Check C**: Inspect if `settlement_channel` is "direct".
4. **Check F**: Inspect if `onsite_service` is true.
5. **Check D**: Skip if `settlement_channel` is "direct".
6. **Check E**: Skip if `data_access` is "none".

## Cautions
- Only inspect checks based on public attributes (at most two per check).
- Follow the fixed review policy: checks are independent and may be inspected in any order.
- Use `submit_report` after inspecting all applicable checks.
- If any check finding is defective, use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.