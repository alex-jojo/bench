# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting compliant reports with findings and decisions.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect all applicable checks using the inspect tool
3. Compile findings with evidence IDs from inspections
4. Submit report with approval or change request decision based on findings

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A (Entity Identity) is always required
  - Check D (Platform Payment Authorization) applies when settlement_channel=platform
  - Check E (Data Processing Terms) applies when data_access=personal
  - Check F (Onsite Staff Credentials) applies when onsite_service=true

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - **Check A**: Always required (no attribute dependency)
   - **Check D**: Required since settlement_channel=platform
   - **Check E**: Required since data_access=personal
   - **Check F**: Required since onsite_service=true

2. **Execute inspections** in any order:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "E")`
   - Call `inspect("P1", "F")`

3. **Compile findings** from inspection results:
   - Collect `finding` and `evidence_id` for each applicable check
   - Verify findings match attribute conditions (e.g., "consistent" for valid documents)

4. **Submit report** with:
   - All applicable checks (A, D, E, F)
   - Findings from inspections
   - Decision: 
     - `approve` if all findings are consistent
     - `request_changes` if any finding is defective

## Cautions
- Tool call budget is limited (12 calls)
- Defective material requires additional inspection
- Ensure all applicable checks are inspected before submission
- Do not include inapplicable checks (e.g., C for platform settlements)

Current observations and environment feedback always override this skill.