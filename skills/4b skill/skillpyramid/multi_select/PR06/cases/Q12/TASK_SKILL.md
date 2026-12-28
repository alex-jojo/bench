# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine applicable review checks and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply checks that depend on at most two attributes.
3. Submit report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, no attribute dependency (multi-select-pr06-r14, multi-select-pr06-r20).
- **Check B (Account Ownership)**: Always required, no attribute dependency (multi-select-pr06-r14, multi-select-pr06-r20).
- **Check D (Platform Payment Authorization)**: Required when `settlement_channel = "platform"` (multi-select-pr06-r14, multi-select-pr06-r20).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true` (multi-select-pr06-r14, multi-select-pr06-r20).
- **Check C**: Not applicable when `settlement_channel = "platform"` (multi-select-pr06-r02, multi-select-pr06-r14).
- **Check E**: Not applicable when `data_access = "none"` (multi-select-pr06-r02, multi-select-pr06-r14).

## Execution Checklist
1. **Check A**: Always inspect (no attribute dependency).
2. **Check B**: Always inspect (no attribute dependency).
3. **Check D**: Inspect if `settlement_channel = "platform"` (current case: yes).
4. **Check F**: Inspect if `onsite_service = true` (current case: yes).
5. **Check C**: Skip (current case: `settlement_channel = "platform"`).
6. **Check E**: Skip (current case: `data_access = "none"`).

## Cautions
- Only inspect checks that depend on profile attributes.
- Use `request_changes` if any check finds a defect (e.g., inconsistent findings).
- Current observations and environment feedback always override this skill.