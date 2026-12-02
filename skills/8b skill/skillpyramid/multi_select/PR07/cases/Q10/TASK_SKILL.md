# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on attribute combinations, inspecting required documentation, and submitting a compliance report.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect material evidence for each applicable check
3. Compile findings and submit a decision

## Retrieved Lessons
- Use tier, settlement attributes, and data access to determine check requirements
- Always inspect mandatory checks (A, E)
- Handle defective findings by requesting changes
- Complete all applicable checks regardless of defects

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always required
   - Check C (Direct Settlement Documents): Required since settlement_channel is direct
   - Check E (Data Processing Terms): Required since data_access is personal
   - Check F (Onsite Staff Credentials): Required since onsite_service is true

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "C")` for Direct Settlement Documents
   - Call `inspect("P1", "E")` for Data Processing Terms
   - Call `inspect("P1", "F")` for Onsite Staff Credentials

3. **Submit Report**:
   - After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Attribute combinations may affect multiple checks
- Defective material requires continued inspection
- Budget limits constrain inspection sequence
- Always complete all applicable checks even if defects are found

Current observations and environment feedback always override this skill.