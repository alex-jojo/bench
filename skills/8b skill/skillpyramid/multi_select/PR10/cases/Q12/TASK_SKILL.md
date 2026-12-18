# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on attribute combinations, inspecting required checks, and submitting findings with an approval or change request decision.

## Possible Strategies
1. Evaluate check applicability using attribute combinations from the retrieved skill
2. Inspect applicable checks using the inspect tool
3. Compile findings and evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A (Entity Identity) is always required
  - Check D (Platform Payment Authorization) required when settlement_channel is platform
  - Check F (Onsite Staff Credentials) required when onsite_service is true

## Execution Checklist
1. **Check Applicability**: 
   - Check A (Entity Identity) is always applicable
   - Check D (Platform Payment Authorization) applicable due to settlement_channel: platform
   - Check F (Onsite Staff Credentials) applicable due to onsite_service: true

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity consistency
   - Call `inspect("P1", "D")` to verify platform authorization
   - Call `inspect("P1", "F")` to verify onsite staff credentials

3. **Compile Findings**:
   - Collect `finding` and `evidence_id` from each inspect call
   - Use findings to determine if any checks are defective

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include all applicable checks with their findings and evidence IDs

## Cautions
- Complete all applicable checks even if defects are found
- Use exact finding values from the inspect tool's response
- Reserve one call for submission (12th call may submit)
- Defective materials require inspection but do not invalidate applicability

Current observations and environment feedback always override this skill.