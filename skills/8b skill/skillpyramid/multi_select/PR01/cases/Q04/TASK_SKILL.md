# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect all applicable checks to gather findings and evidence
3. Submit a comprehensive report with findings and decision

## Retrieved Lessons
- Use public attributes to determine check applicability
- Always inspect checks even if defects are found
- Material defects require request_changes but other checks must still be completed

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - Check A: Always required
   - Check B: Required (supplier_tier is standard)
   - Check C: Required (settlement_channel is direct)
   - Check E: Required (data_access is personal)
   - Check F: Not required (onsite_service is false)
   - Check D: Not required (settlement_channel is direct)

2. **Inspect checks** in any order:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "E")`

3. **Collect findings** from successful inspections:
   - For each check, use returned `finding` and `evidence_id`

4. **Submit report** with all applicable checks:
   - Include checks A, B, C, E with their findings and evidence IDs
   - Decision: `approve` if all findings are consistent, `request_changes` if any findings are defective

## Cautions
- Attribute combinations may have unexpected interactions
- Ensure all applicable checks are inspected before submission
- Material defects require request_changes but other checks must still be completed
- Do not inspect non-applicable checks to conserve tool calls

Current observations and environment feedback always override this skill.