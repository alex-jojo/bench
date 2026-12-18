# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications based on attribute values and submit a findings report with decision.

## Possible Strategies
1. Always execute Check A (Entity identity) first
2. Apply conditional checks based on attribute combinations:
   - Check C (Direct settlement documents) if settlement_channel = direct
   - Check E (Data processing terms) if data_access ≠ none
   - Check B (Account ownership) if settlement_region = overseas
   - Check F (Onsite staff credentials) if onsite_service = true
3. Inspect all applicable checks in any order
4. Submit report with findings and decision

## Retrieved Lessons
- Check A is always required as a prerequisite
- Check C applies when settlement_channel is direct
- Check E applies when data_access is not "none"
- Check B depends on settlement_region being overseas
- Check F depends on onsite_service being true
- All checks must be inspected before submission

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "C")` for direct settlement documents
3. Call `inspect("P1", "E")` for data processing terms
4. Collect findings and evidence IDs from all inspections
5. Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Check A must be executed unconditionally first
- Do not assume check requirements based on names
- Verify applicability using attribute combinations
- Reserve final call for submission
- Continue inspecting all checks even if defects are found

Current observations and environment feedback always override this skill.