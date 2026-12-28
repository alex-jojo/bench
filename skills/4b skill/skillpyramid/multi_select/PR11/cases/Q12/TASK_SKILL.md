# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application using predefined checks (A-F) based on public attributes and submit findings with a decision.

## Possible Strategies
1. Map checks to attributes using the fixed review policy.
2. Inspect applicable checks in any order.
3. Submit findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- Check A: Always required (entity identity)
- Check B: Required when supplier_tier is standard
- Check C: Required when settlement_channel is direct
- Check D: Required when settlement_channel is platform
- Check E: Required when data_access is not none
- Check F: Required when onsite_service is true

## Execution Checklist
1. **Determine applicable checks**:
   - Check A: Always required
   - Check B: Supplier tier is standard → required
   - Check C: Settlement channel is platform → not required
   - Check D: Settlement channel is platform → required
   - Check E: Data access is none → not required
   - Check F: Onsite service is true → required

2. **Inspect each applicable check**:
   - Call `inspect("P1", "A")` → get finding and evidence_id
   - Call `inspect("P1", "B")` → get finding and evidence_id
   - Call `inspect("P1", "D")` → get finding and evidence_id
   - Call `inspect("P1", "F")` → get finding and evidence_id

3. **Compile findings**:
   - Include checks A, B, D, F in report
   - Use findings from inspect calls (e.g., "consistent", "defective")

4. **Submit report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Inspect all applicable checks even if defects are found.
- Use material_handles (A-M6) for inspect calls.
- Ensure findings match the inspection results (e.g., "consistent" for valid checks).
- Do not assume checks are required based on attribute names; verify via inspection.