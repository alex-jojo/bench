# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine which checks (A-F) are applicable and submit a report with findings and decision.

## Possible Strategies
1. Identify applicable checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report using `submit_report`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (no attributes involved). 
- **Check B (Account Ownership)**: Always required (no attributes involved). 
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service = true`. 
- **Check C (Direct Settlement Documents)**: Requires `settlement_channel = "direct"` and `data_access ≠ "none"`. Not applicable here (`data_access = "none"`).
- **Check D (Platform Payment Authorization)**: Requires `settlement_channel = "platform"`. Not applicable here (`settlement_channel = "direct"`).
- **Check E (Data Processing Terms)**: Requires `data_access ∈ ["anonymous", "personal"]`. Not applicable here (`data_access = "none"`).

## Execution Checklist
1. **Check A**: 
   - Inspect using `inspect("P1", "A")`.
   - Expected finding: "consistent" (reward = 1).

2. **Check B**: 
   - Inspect using `inspect("P1", "B")`.
   - Expected finding: "consistent" (reward = 1).

3. **Check F**: 
   - Inspect using `inspect("P1", "F")`.
   - Expected finding: "consistent" (reward = 1).

4. **Submit Report**:
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" })` if all findings are consistent.
   - Use "request_changes" if any finding is defective.

## Cautions
- Do not assume checks are required based on attribute names. Verify conditions against the policy.
- Uninspected checks (e.g., C, D, E) are not labeled. Complete all applicable checks even if defects are found.
- Use the provided `inspect` and `submit_report` tools strictly as per the action space.