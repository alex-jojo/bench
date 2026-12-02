# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings according to policy rules.

## Possible Strategies
1. Determine applicable checks using attribute combinations (settlement_channel/data_access, onsite_service/settlement_region, etc.)
2. Execute inspections for all applicable checks in any order
3. Compile findings and submit report with decision based on inspection results

## Retrieved Lessons
- **check-applicability-attribute-combinations**: Checks depend on at most two attributes (e.g., settlement_channel determines C and B, data_access determines E, onsite_service determines F)
- **multi-select-pr11-r12**: Always include Check A (Entity Identity) as it's universally applicable
- **multi-select-pr11-r17**: Use shared applicability logic for consistent decision-making

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A (Entity Identity) - Always applicable
   - Check B (Account Ownership) - settlement_channel is "direct"
   - Check C (Direct Settlement Documents) - settlement_channel is "direct"
   - Check E (Data Processing Terms) - data_access is "personal"
   - Check F (Onsite Staff Credentials) - onsite_service is true
   - Check D (Platform Payment Authorization) - skipped (settlement_channel is direct)

2. **Execute Inspections**:
   - inspect("P1", "A") - Verify entity identity match
   - inspect("P1", "B") - Compare account owner entity ID
   - inspect("P1", "C") - Validate direct settlement documents
   - inspect("P1", "E") - Confirm data processing terms
   - inspect("P1", "F") - Verify onsite staff credentials

3. **Submit Report**:
   - Collect findings and evidence IDs from inspections
   - Use `request_changes` if any finding is defective
   - Use `approve` if all findings are consistent

## Cautions
- Policy rules are fixed and must be followed exactly
- Do not assume missing attribute values or external context
- Complete all applicable checks even if a material defect is found
- Reserve one call to submit the final report

Current observations and environment feedback always override this skill.