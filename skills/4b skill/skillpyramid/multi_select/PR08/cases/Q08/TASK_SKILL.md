# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify applicable supplier review checks (A–F) based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Apply checks, collect findings, and submit a report with decision.

## Possible Strategies
1. Map checks to attributes using fixed rules:
   - A/B always apply
   - C/D mutually exclusive (platform → D applies)
   - E applies if data_access ≠ "none"
   - F applies if onsite_service = "true"
2. Inspect applicable checks in any order
3. Aggregate findings and decide approval/status

## Retrieved Lessons
- Always apply A and B regardless of attributes
- C/D exclusivity based on settlement_channel
- E requires data_access ≠ "none"
- F requires onsite_service = "true"

## Execution Checklist
1. **Determine applicable checks**:
   - A: Always apply
   - B: Always apply
   - C: Not apply (channel is platform)
   - D: Apply (channel is platform)
   - E: Apply (data_access is personal)
   - F: Not apply (onsite_service is false)

2. **Inspect checks**:
   - Call `inspect("P1", "A")` → Record finding/evidence
   - Call `inspect("P1", "B")` → Record finding/evidence
   - Call `inspect("P1", "D")` → Record finding/evidence
   - Call `inspect("P1", "E")` → Record finding/evidence

3. **Compile findings**:
   - If any finding is "defective" (e.g., "subject_identity_mismatch"), use `request_changes`
   - Otherwise, use `approve`

4. **Submit report**:
   - Include all four checks with findings/evidence
   - Use `submit_report("P1", {checks: [...], decision: ...})`

## Cautions
- Always complete all applicable checks even if defects are found
- Use only attributes explicitly mentioned in the task
- Inspect checks in any order
- Verify findings match the check's expected outcome
- Submit report only after all applicable checks are inspected

Current observations and environment feedback always override this skill.