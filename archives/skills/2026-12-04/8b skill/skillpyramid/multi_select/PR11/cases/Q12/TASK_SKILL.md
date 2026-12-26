# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on findings.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check to gather findings and evidence
3. Compile findings into a report
4. Submit report with approval or change request decision

## Retrieved Lessons
- **Attribute-based applicability**: Use combinations of up to two attributes to determine check requirements
- **Check prioritization**: Inspect checks with confirmed applicability first (e.g., F for onsite_service=true)
- **Consistent workflow**: Follow the inspect-inspect-submit pattern for reliable results

## Execution Checklist
1. **Determine Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check D (Platform Payment Authorization): settlement_channel == "platform"
   - Check F (Onsite Staff Credentials): onsite_service == true

2. **Inspect Checks** (in any order):
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "F")`

3. **Submit Report**:
   - Include findings and evidence IDs from inspections
   - Use `request_changes` if any finding is defective
   - Use `approve` if all findings are consistent

## Cautions
- **Tool Call Budget**: 12 calls available - reserve one for submission
- **Attribute Dependencies**: Rules are fixed across applications
- **Defective Materials**: Inspect even if material appears defective
- **Order Flexibility**: Checks can be inspected in any order

Current observations and environment feedback always override this skill.