# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications using attribute-based rules, inspect required checks, and submit a report with findings and decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect checks in the order: A (always required), D (platform channel), F (onsite service)
3. Collect findings and evidence IDs from inspections
4. Submit report with findings and decision based on consistency

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order and workflow from multi-select-pr04-r16
- Report submission logic from multi-select-pr04-r17

## Execution Checklist
1. **Check A (Entity Identity)** - Always required
   - Call: inspect("P1", "A")
   - Verify: Compare applicant's name with credential

2. **Check D (Platform Payment Authorization)** - settlement_channel is "platform"
   - Call: inspect("P1", "D")
   - Verify: Check authorizing entity and signature verification

3. **Check F (Onsite Staff Credentials)** - onsite_service is true
   - Call: inspect("P1", "F")
   - Verify: Confirm staff employer and credential validity

4. **Submit Report**
   - Collect findings from all applicable checks
   - Use approve if all findings are consistent
   - Use request_changes if any finding is defective

## Cautions
- Attribute-based rules may not cover all edge cases
- Ensure all applicable checks are inspected before submission
- Defective findings require request_changes decision
- Always use the correct application_id ("P1") for inspections
- Reserve one call for submission (12th call may submit)

Current observations and environment feedback always override this skill.