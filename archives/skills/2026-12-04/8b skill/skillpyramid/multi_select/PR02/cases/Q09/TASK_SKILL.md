# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision.

## Possible Strategies
1. Evaluate the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Apply check applicability rules based on attribute pairs
3. Execute inspections for applicable checks
4. Submit findings and make a decision

## Retrieved Lessons
- **Check F (Onsite Staff Credentials)**: Only applicable when onsite_service == true (current profile shows false, so not applicable)
- **Check A (Entity Identity)**: Always required (reward 1 in historical records)
- **Check B (Account Ownership)**: Applicable when settlement_region == domestic (current profile matches)
- **Check E (Data Processing Terms)**: Required when data_access == personal (current profile matches)
- **Check D (Platform Payment Authorization)**: Applicable when settlement_channel == platform (current profile matches)
- **Check C (Direct Settlement Documents)**: Not applicable (settlement_channel is platform, not direct)

## Execution Checklist
1. **Inspect Check A** (Entity Identity) - Always required
2. **Inspect Check B** (Account Ownership) - settlement_region is domestic
3. **Inspect Check D** (Platform Payment Authorization) - settlement_channel is platform
4. **Inspect Check E** (Data Processing Terms) - data_access is personal
5. **Submit Report** with findings from inspections

## Cautions
- Continue inspecting all applicable checks even after finding defects
- Ensure findings match inspection results
- Use `request_changes` if any applicable finding is defective
- Reserve one call for submission

Current observations and environment feedback always override this skill.