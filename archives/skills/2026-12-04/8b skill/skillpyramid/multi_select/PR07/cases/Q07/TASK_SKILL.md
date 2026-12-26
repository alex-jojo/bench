# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by identifying applicable checks based on attributes, inspecting required documentation, and submitting compliance reports with approval or change requests.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks for compliance
3. Compile findings with evidence IDs
4. Submit final report with approval or change request decision

## Retrieved Lessons
- Use attribute combinations to determine check requirements:
  - Check A (Entity Identity): Always required
  - Check C (Direct Settlement Documents): Required when settlement_channel is direct
  - Check F (Onsite Staff Credentials): Required when onsite_service is true

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check C (Direct Settlement Documents) - settlement_channel is direct
   - Check F (Onsite Staff Credentials) - onsite_service is true

2. **Inspect Required Checks**:
   - Call `inspect("P1", "A")` for Entity Identity verification
   - Call `inspect("P1", "C")` for Direct Settlement Documents validation
   - Call `inspect("P1", "F")` for Onsite Staff Credentials check

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from each inspect call
   - Verify findings against material evidence

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "approve" if all findings are consistent, otherwise "request_changes"

## Cautions
- Ensure checks are evaluated based on exact attribute values
- Complete all applicable checks regardless of defects
- Verify all required documentation is inspected before submission
- Reserve one call to finish with submit_report

Current observations and environment feedback always override this skill.