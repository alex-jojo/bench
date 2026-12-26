# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for a supplier application based on attribute combinations, inspect required checks, compile findings, and submit a report with the correct decision.

## Possible Strategies
1. Identify applicable checks using attribute pairs (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report with appropriate decision (approve/request_changes)

## Retrieved Lessons
- Checks are required based on attribute pairs (e.g., data_access=personal triggers Check E, settlement_channel=direct triggers Check C)
- Always inspect Check A (Entity Identity) as it's universally required
- Some checks depend on multiple attributes (e.g., Check D requires settlement_channel=platform or settlement_region=overseas)
- Continue inspecting all checks even after finding defects

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always required
   - Check C (Direct Settlement Documents) - settlement_channel=direct
   - Check D (Platform Payment Authorization) - settlement_region=overseas
   - Check E (Data Processing Terms) - data_access=personal

2. **Inspect Checks**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "E")`

3. **Compile Report**:
   - Use findings from inspections
   - Use `submit_report` with all applicable checks
   - Decision: `approve` if all findings are consistent, else `request_changes`

## Cautions
- Some checks may have conflicting applicability rules across trajectories
- Always verify findings against material evidence
- Continue inspecting all checks even after finding defects
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.