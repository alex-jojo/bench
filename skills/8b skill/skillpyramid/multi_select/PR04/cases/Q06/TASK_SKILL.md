# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations and submitting a compliant report.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect applicable checks in sequence
3. Aggregate findings with evidence IDs
4. Submit report with approval or change request decision

## Retrieved Lessons
- Attribute-based check selection from check-applicability-attribute-rules
- Applicability rules for premium tiers and platform settlements from multi-select-pr04-r16
- Inspection workflow from multi-select-pr04-r17

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity identity): Always required
   - Check D (Platform payment authorization): Required when settlement_channel == "platform"
   - Other checks (B, C, E, F) are not applicable for this profile

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "D")` to verify platform authorization

3. **Submit Report**:
   - Include findings from checks A and D with evidence IDs
   - Use `approve` if all findings are consistent, otherwise use `request_changes`

## Cautions
- Policy is fixed across applications
- Tool_call_budget is limited (12 calls)
- Always inspect all applicable checks even if defects are found
- Defective material requires inspection but doesn't invalidate applicability

Current observations and environment feedback always override this skill.