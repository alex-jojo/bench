# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting required materials, and submitting compliance reports with findings and decisions.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the retrieved rules
2. Inspect each applicable check's material evidence
3. Compile findings and evidence IDs from inspections
4. Submit a report with approval or change request decision

## Retrieved Lessons
- Use the supplier-application-check-applicability-rules to determine check requirements based on:
  - supplier_tier (standard/premium)
  - settlement_region (domestic/overseas)
  - settlement_channel (direct/platform)
  - data_access (none/anonymous/personal)
  - onsite_service (true/false)

## Execution Checklist
1. **Check Applicability** (using current profile):
   - Check A: Always required (entity identity)
   - Check B: Required due to overseas settlement_region
   - Check C: Required due to direct settlement_channel
   - Check D: Not required (platform channel not used)
   - Check E: Not required (data_access is anonymous)
   - Check F: Not required (onsite_service is false)

2. **Inspect Materials** (call inspect for each applicable check):
   - inspect("P1", "A") → verify entity identity match
   - inspect("P1", "B") → verify account ownership match
   - inspect("P1", "C") → validate direct settlement documents

3. **Compile Findings**:
   - Collect findings and evidence IDs from inspections
   - Check for defective findings (e.g., "subject_identity_mismatch")

4. **Submit Report** (reserve final call):
   - submit_report("P1", {
       "checks": [applicable checks with findings and evidence IDs],
       "decision": "approve" or "request_changes"
     })

## Cautions
- Ensure checks are applied based on exact attribute relationships, not assumptions
- Verify findings against material facts from inspections
- Complete all applicable checks even if defects are found
- Monitor tool_call_budget (12 calls max, reserve 1 for submission)

Current observations and environment feedback always override this skill.