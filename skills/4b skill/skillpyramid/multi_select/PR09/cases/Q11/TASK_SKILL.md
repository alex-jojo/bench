# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to determine which review checks (A–F) are applicable based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Check A (Entity Identity)**: Always applicable if `data_access = "anonymous"`.
2. **Check C (Direct Settlement Documents)**: Always applicable if `settlement_channel = "direct"`.
3. **Check B (Account Ownership)**: Only applicable if `supplier_tier = "premium"`.
4. **Check F (Onsite Staff Credentials)**: Only applicable if `onsite_service = "true"`.
5. **Check D (Platform Payment Authorization)**: Only applicable if `settlement_channel = "platform"`.
6. **Check E (Data Processing Terms)**: Only applicable if `data_access = "personal"`.

## Retrieved Lessons
- **Check A**: Always applies when `data_access = "anonymous"` (current value: "anonymous").
- **Check C**: Always applies when `settlement_channel = "direct"` (current value: "direct").
- **Check B**: Not applicable because `supplier_tier = "standard"` (not "premium").
- **Check F**: Not applicable because `onsite_service = "false"`.
- **Check D**: Not applicable because `settlement_channel = "direct"` (not "platform").
- **Check E**: Not applicable because `data_access = "anonymous"` (not "personal").

## Execution Checklist
1. **Check A**: Inspect to verify entity identity consistency.
2. **Check C**: Inspect to validate direct settlement documents.
3. **Check B**: Skip due to `supplier_tier = "standard"`.
4. **Check F**: Skip due to `onsite_service = "false"`.
5. **Check D**: Skip due to `settlement_channel = "direct"`.
6. **Check E**: Skip due to `data_access = "anonymous"`.

## Cautions
- Ensure checks are evaluated against the correct attributes.
- If any check finds a defect (e.g., invalid documents), submit `request_changes`.
- Unresolved cases (e.g., Check B) require further evidence or policy clarification.

Current observations and environment feedback always override this skill.