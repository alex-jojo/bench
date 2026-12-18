# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes and submitting a findings report using the inspect and submit_report tools.

## Possible Strategies
1. Determine applicable checks using attribute relationships from the retrieved rules
2. Inspect each applicable check to gather findings and evidence IDs
3. Submit a comprehensive report with findings and decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Check B, D, and E have conditional requirements based on specific attributes

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - Check A (Always required)
   - Check C (settlement_channel: direct)
   - Check F (onsite_service: true)

2. **Inspect checks in any order** using the inspect function:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "F")`

3. **Collect findings** from successful inspections:
   - For each check, use returned `finding` and `evidence_id`

4. **Submit report** with all applicable checks:
   - Call `submit_report("P1", {checks: [A, C, F findings], decision: "approve/request_changes"})`

## Cautions
- Verify that all applicable checks are inspected regardless of initial findings
- Ensure findings match inspection results before submission
- Be aware that attribute relationships may not align with check names
- Monitor tool_call_budget (12 calls max)

Current observations and environment feedback always override this skill.