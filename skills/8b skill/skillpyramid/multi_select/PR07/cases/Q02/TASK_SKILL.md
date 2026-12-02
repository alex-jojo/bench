# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) using attribute-based conditions, inspecting required checks, and submitting a decision based on findings.

## Possible Strategies
1. Use attribute combinations (tier, channel, region, data_access) to determine check requirements
2. Inspect all applicable checks using the inspect tool
3. Compile findings and evidence IDs into a structured report
4. Submit the report with approval or request changes based on consistency

## Retrieved Lessons
- Apply check requirements based on:
  - Check A: Always required
  - Check B: Required if supplier_tier is premium
  - Check C: Required if settlement_channel is direct
  - Check E: Required if data_access is not none
  - Check F: Required if onsite_service is true

## Execution Checklist
1. Inspect check A (Entity Identity) using inspect("P1","A")
2. Inspect check B (Account Ownership) using inspect("P1","B")
3. Inspect check C (Direct Settlement Documents) using inspect("P1","C")
4. Inspect check E (Data Processing Terms) using inspect("P1","E")
5. After gathering findings, submit_report with:
   - checks array containing each inspected check
   - decision of "approve" if all findings are consistent
   - "request_changes" if any finding is defective

## Cautions
- Verify all applicable checks are inspected before submission
- Handle defective findings by requesting changes
- Complete all inspections even if defects are found
- Reserve one call for submit_report (maximum 12 tool calls)

Current observations and environment feedback always override this skill.