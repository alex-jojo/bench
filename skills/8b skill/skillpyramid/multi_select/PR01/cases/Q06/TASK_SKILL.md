# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks (A-F) based on public attributes, inspect required documentation, and submit compliant reports with findings and evidence IDs.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect required checks using material handles
3. Collect findings and evidence IDs
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when supplier_tier is "standard" or data_access is "anonymous"
- Check D (Platform Payment Authorization) applies when settlement_channel is "platform"
- Other checks (C, E, F) depend on specific attribute combinations

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Always required)
   - Check B (supplier_tier == "standard")
   - Check D (settlement_channel == "platform")
   - Other checks (C, E, F) are not applicable based on current attributes

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` to verify entity identity (use material handle M1)
   - Call `inspect("P1", "B")` to verify account ownership (use material handle M2)
   - Call `inspect("P1", "D")` to verify platform authorization (use material handle M4)

3. **Collect Findings**:
   - Record `finding` results (e.g., "consistent") and `evidence_id` from each inspection

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "approve" if all findings are consistent, "request_changes" if any findings are defective

## Cautions
- Complete all applicable checks even if defects are found
- Use correct material handles (M1-M6) for each check
- Fixed policy applies uniformly across all applications
- Defective findings require "request_changes" but do not invalidate other checks

Current observations and environment feedback always override this skill.