# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting a report with approval or request_changes.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A, D in this case)
2. Inspect required materials for each applicable check
3. Aggregate findings and submit a report with decision

## Retrieved Lessons
- Use settlement_channel, data_access, and supplier_tier to determine check applicability
- Always inspect mandatory checks (A, E)
- Handle defective findings by requesting changes
- Complete all applicable checks regardless of defects

## Execution Checklist
1. **Check A (Entity Identity)**: 
   - Inspect using `inspect("P1", "A")`
   - Verify applicant's name matches credential (material handle M1)
2. **Check D (Platform Payment Authorization)**: 
   - Inspect using `inspect("P1", "D")`
   - Validate authorizing entity and signature verification (material handle M4)
3. **Submit Report**: 
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include findings and evidence IDs from inspections
   - Decision: approve if all findings are consistent, otherwise request_changes

## Cautions
- Attribute-based rules may not cover all edge cases
- Ensure all applicable checks are inspected before submission
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.