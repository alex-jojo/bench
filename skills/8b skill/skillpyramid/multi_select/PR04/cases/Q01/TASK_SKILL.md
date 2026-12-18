# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on findings.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Prioritize Check A (Entity Identity) as always required
3. Inspect platform-specific checks (D) and onsite checks (F) based on current attributes
4. Submit findings with evidence IDs and make approval decision

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order and reporting logic from multi-select-pr04-r16
- Verification requirements from multi-select-pr04-r17

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check D (Platform Payment Authorization) - settlement_channel is platform
   - Check F (Onsite Staff Credentials) - onsite_service is true

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` for entity identity verification
   - Call `inspect("P1", "D")` for platform authorization check
   - Call `inspect("P1", "F")` for onsite staff credentials

3. **Submit Report**:
   - Include findings from A, D, and F with evidence IDs from M1, M4, and M6
   - Use `approve` if all findings are consistent

## Cautions
- Verify attribute values match check conditions
- Ensure all applicable checks are inspected
- Use proper decision criteria based on findings
- Current observations override all pre-defined strategies

Current observations and environment feedback always override this skill.