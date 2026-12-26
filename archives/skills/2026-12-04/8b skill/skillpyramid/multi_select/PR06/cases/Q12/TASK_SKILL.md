# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a compliant review report with approval or change request decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to obtain findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or change request decision

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A (Entity identity) is always required
  - Check B (Account ownership) is always required
  - Check D (Platform payment authorization) applies when settlement_channel is platform
  - Check F (Onsite staff credentials) applies when onsite_service is true

## Execution Checklist
1. **Check Applicability** (no tool call needed):
   - Check A: Always applicable
   - Check B: Always applicable
   - Check D: Applicable (settlement_channel is platform)
   - Check F: Applicable (onsite_service is true)
   - Check C: Not applicable (settlement_channel is not direct)
   - Check E: Not applicable (data_access is none)

2. **Inspect Applicable Checks** (use inspect function):
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "D")` to verify platform authorization
   - Call `inspect("P1", "F")` to verify onsite credentials

3. **Submit Report** (use submit_report function):
   - Include all applicable checks with findings and evidence IDs
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any findings are defective

## Cautions
- Tool call budget limits inspection depth (12 calls available)
- Defective findings require continuing inspections
- Submission must include all applicable checks
- Always verify findings against historical trajectories

Current observations and environment feedback always override this skill.