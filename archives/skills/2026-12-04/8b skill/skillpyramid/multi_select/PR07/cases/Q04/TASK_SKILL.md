# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect all applicable checks to gather evidence
3. Submit a comprehensive report with findings and decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability:
  - Check A (Entity Identity): Always required
  - Check B (Account Ownership): Required if supplier_tier == "premium"
  - Check C (Direct Settlement Documents): Required if settlement_channel == "direct"
  - Check D (Platform Payment Authorization): Required if settlement_channel == "platform"
  - Check E (Data Processing Terms): Required if data_access != "none"
  - Check F (Onsite Staff Credentials): Required if onsite_service == true

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Always required)
   - Check C (settlement_channel is direct)
   - Check E (data_access is personal)

2. **Inspect Checks**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "E")`

3. **Submit Report**:
   - Use findings from inspections
   - Decision: `approve` if all findings are consistent, otherwise `request_changes`

## Cautions
- Always inspect mandatory checks (A, E)
- Conserve tool calls by only inspecting applicable checks
- Complete all applicable checks regardless of defects
- Ensure findings match material evidence

Current observations and environment feedback always override this skill.