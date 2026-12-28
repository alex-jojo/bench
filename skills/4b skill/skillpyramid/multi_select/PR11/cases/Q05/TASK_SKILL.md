# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine applicable checks (A-F), inspect each check for findings, and submit a report with findings and decision.

## Possible Strategies
1. Map supplier attributes to applicable checks using predefined rules.
2. Inspect each applicable check to determine findings and evidence.
3. Compile findings into a report and submit with decision (approve/request_changes).

## Retrieved Lessons
- **supplier-check-applicability-rules**: Map attributes to checks based on predefined conditions. 
  - Check A: Always required (entity identity)
  - Check C: Required when settlement_channel is direct
  - Check F: Required when onsite_service is true

## Execution Checklist
1. **Determine applicable checks**:
   - Check A: Always required
   - Check C: Required (settlement_channel is direct)
   - Check F: Required (onsite_service is true)
   - Check B, D, E: Not required based on attributes

2. **Inspect each applicable check**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "F")` to confirm onsite staff credentials

3. **Compile findings**:
   - Use findings from inspect calls to determine if any checks are defective
   - If any check returns "defective" finding, set decision to "request_changes"
   - Otherwise, set decision to "approve"

4. **Submit report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always inspect all applicable checks even if defects are found
- Ensure checks are ordered correctly based on attribute combinations
- Verify that findings align with the predefined finding categories
- Use the exact check IDs and finding categories as defined in the tool specifications
- Do not assume any check is required beyond the defined attribute mappings