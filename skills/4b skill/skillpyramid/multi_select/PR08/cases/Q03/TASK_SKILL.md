# Supplier Review Check Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify and execute applicable checks (A–F) for a supplier application based on public attributes, then submit a report with findings and a decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules.
2. Inspect each applicable check using the `inspect` tool.
3. Aggregate findings and evidence IDs.
4. Submit a report with findings and decision based on results.

## Retrieved Lessons
- **Always apply checks A and B** regardless of attributes.
- **Check C and D are mutually exclusive** based on `settlement_channel`.
- **Check E applies only when `data_access` is not "none"**.
- **Check F applies only when `onsite_service` is "true"**.

## Execution Checklist
1. **Determine applicable checks**:
   - Check A (Entity identity): Always required.
   - Check B (Account ownership): Always required.
   - Check D (Platform payment authorization): Required (settlement_channel is "platform").
   - Check E (Data processing terms): Required (data_access is "personal").
   - Check F (Onsite staff credentials): Required (onsite_service is "true").

2. **Inspect each applicable check**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "B")` to verify account ownership.
   - Call `inspect("P1", "D")` to verify platform authorization.
   - Call `inspect("P1", "E")` to verify data terms.
   - Call `inspect("P1", "F")` to verify onsite credentials.

3. **Record findings and evidence IDs** from each inspection.

4. **Submit the report**:
   - Include all applicable checks with their findings and evidence IDs.
   - Decide "approve" if all checks are consistent; otherwise, "request_changes".

## Cautions
- Ensure checks are only applied if their conditions are met (e.g., `settlement_channel` determines C/D exclusivity).
- Inspect all applicable checks even if defects are found.
- Use the `submit_report` function only after completing all inspections.
- Current observations and environment feedback always override this skill.