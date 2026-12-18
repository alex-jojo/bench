# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting reports with findings and decisions.

## Possible Strategies
1. Determine applicable checks using attribute interactions:
   - Check A (Entity Identity): Always required
   - Check B (Account Ownership): Required due to supplier tier being standard
   - Check C (Direct Settlement Documents): Required due to direct settlement channel
   - Check E (Data Processing Terms): Required due to personal data access
   - Check F (Onsite Staff Credentials): Required due to onsite service being true
   - Check D (Platform Payment Authorization): Not required as settlement channel is direct

2. Inspect all applicable checks in any order using the inspect tool
3. Collect findings and evidence IDs from successful inspections
4. Submit report with decision based on findings consistency

## Retrieved Lessons
- Check applicability follows fixed rules based on at most two attributes
- Always inspect all applicable checks regardless of findings
- Defective findings require request_changes but do not invalidate applicability
- Submission must include all applicable checks with their findings

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A: Always required
   - Check B: Supplier tier is standard
   - Check C: Settlement channel is direct
   - Check E: Data access is personal
   - Check F: Onsite service is true

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity using material M1
   - Call `inspect("P1", "B")` to check account ownership with material M2
   - Call `inspect("P1", "C")` for direct settlement documents (material M3)
   - Call `inspect("P1", "E")` to validate data processing terms (material M5)
   - Call `inspect("P1", "F")` for onsite staff credentials (material M6)

3. **Collect Findings**:
   - Store `finding` and `evidence_id` from each successful inspection

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any findings are defective

## Cautions
- Policy is fixed across all applications
- Each check depends on at most two attributes
- Check order does not affect outcomes
- Defective material may still require inspection
- Always complete all applicable checks before submission

Current observations and environment feedback always override this skill.