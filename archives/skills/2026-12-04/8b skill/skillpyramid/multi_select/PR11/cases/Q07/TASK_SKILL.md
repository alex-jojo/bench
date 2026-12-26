# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks, inspecting required validations, and submitting a compliant report.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check to collect findings
3. Submit a report with findings and decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability (settlement_channel, data_access, onsite_service)
- Always inspect all applicable checks regardless of findings
- Use fixed policy rules for validation

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check B (Account Ownership): `settlement_channel == "direct"` (reward 1)
   - Check C (Direct Settlement Documents): `settlement_channel == "direct"` (reward 1)
   - Check F (Onsite Staff Credentials): `onsite_service == true` (reward 1)
   - Check A (Entity Identity): Always applicable (reward 1)
   - Check D and E: Not applicable due to attribute values

2. **Inspect Checks**:
   - Call `inspect("P1", "B")` for account ownership verification
   - Call `inspect("P1", "C")` for direct settlement validation
   - Call `inspect("P1", "F")` for onsite credentials check
   - Call `inspect("P1", "A")` for entity identity match

3. **Submit Report**:
   - Compile findings from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve"})` if all findings are consistent

## Cautions
- Complete all applicable checks even if defects are found
- Follow fixed policy rules across applications
- Use only the current application ID ("P1") for all operations
- Reserve one call for final submission

Current observations and environment feedback always override this skill.