# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting a decision to approve or request changes.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks in parallel
3. Compile findings and submit report with decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability
- Always inspect Check A (Entity Identity) as it's universally required
- Apply checks based on specific attribute conditions:
  - Check B (Account Ownership) when settlement_channel is direct or tier is premium
  - Check C (Direct Settlement Documents) when settlement_channel is direct
  - Check F (Onsite Staff Credentials) when onsite_service is true

## Execution Checklist
1. **Determine Applicability**:
   - Check A: Always applicable
   - Check B: settlement_channel == "direct" or supplier_tier == "premium"
   - Check C: settlement_channel == "direct"
   - Check F: onsite_service == true

2. **Inspect Materials**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "F")`

3. **Submit Report**:
   - Compile findings from inspections
   - Use `submit_report` with all applicable checks
   - Decide `approve` if all findings are consistent, otherwise `request_changes`

## Cautions
- Reserve final call for submission
- Handle defective materials by requesting changes
- Ensure all applicable checks are inspected before submission
- Verify findings match attribute-based applicability rules

Current observations and environment feedback always override this skill.