# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision with findings and evidence.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A, B, D, F in this case)
2. Inspect each applicable check to obtain findings and evidence IDs
3. Compile findings into a report
4. Submit report with approval or request changes based on findings

## Retrieved Lessons
- Always inspect checks A and B first as they are always required
- Check D is required for platform settlement channel
- Check F is required for onsite service
- Complete all applicable checks even after defects

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check B (Account Ownership) - Always required
   - Check D (Platform Payment Authorization) - Required due to platform settlement channel
   - Check F (Onsite Staff Credentials) - Required due to onsite service

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "D")` to check platform authorization
   - Call `inspect("P1", "F")` to verify onsite credentials

3. **Collect Evidence**:
   - Store findings and evidence IDs from each successful inspection

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})` with all findings

## Cautions
- Ensure correct checks are selected based on attribute combinations
- Handle defective material by using `request_changes` if any findings are inconsistent
- Reserve final call for submission to avoid budget exhaustion
- Verify all checks are inspected before submission

Current observations and environment feedback always override this skill.