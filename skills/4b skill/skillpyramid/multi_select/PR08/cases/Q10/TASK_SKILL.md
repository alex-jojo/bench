# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify applicable checks (A–F) for a supplier application based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Inspect applicable checks, collect findings, and submit a report with decision criteria.

## Possible Strategies
1. Use attribute values to determine applicable checks (A–F) using predefined rules.
2. Inspect each applicable check using the `inspect` tool.
3. Aggregate findings, evidence IDs, and decision criteria.
4. Submit a report with findings and decision (approve/request_changes).

## Retrieved Lessons
- Always apply checks A and B regardless of attributes.
- Check C and D are mutually exclusive based on settlement_channel.
- Check E applies when data_access is not "none".
- Check F applies when onsite_service is "true".

## Execution Checklist
1. **Identify applicable checks**:
   - Check A: Always applicable.
   - Check B: Always applicable.
   - Check C: Not applicable (settlement_channel is direct).
   - Check D: Not applicable (settlement_channel is direct).
   - Check E: Applicable (data_access is personal).
   - Check F: Applicable (onsite_service is true).

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` to check entity identity.
   - Call `inspect("P1", "B")` to check account ownership.
   - Call `inspect("P1", "E")` to check data processing terms.
   - Call `inspect("P1", "F")` to check onsite staff credentials.

3. **Compile findings**:
   - Record findings and evidence IDs from successful inspections.
   - Use findings to determine if any checks are defective.

4. **Submit report**:
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" or "request_changes" })`.

## Cautions
- Ensure checks are only inspected once.
- Use correct application ID ("P1") for all tool calls.
- Handle defective materials as per policy (inspect defective material for 1 reward).
- Complete all applicable checks even if defects are found.
- Use the `inspect` tool for each applicable check in any order.
- Validate that findings align with the check's expected outcome.
- Submit the report with exactly the applicable checks and correct decision.