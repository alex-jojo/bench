# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate check applicability using attribute combinations, inspect required checks, and submit a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks in any order
3. Compile findings and submit a report with approve/request_changes decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability (settlement_channel, data_access, onsite_service, supplier_tier)
- Always inspect Check A (Entity Identity) as it's universally applicable
- Inspect Check D (Platform Payment Authorization) when settlement_channel is platform
- Complete all applicable checks regardless of findings

## Execution Checklist
1. **Check Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check D (Platform Payment Authorization): Applicable since settlement_channel is platform

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "D")` to verify platform authorization

3. **Submit Report**:
   - Include findings from A and D with evidence IDs
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Cautions
- Only inspect checks that are confirmed applicable
- Complete all applicable checks even after finding defects
- Do not inspect non-applicable checks to conserve budget
- Verify findings against material facts from inspections

Current observations and environment feedback always override this skill.