# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and service attributes according to a fixed organizational policy.

## Possible Strategies
1. Map checks to attributes using observed patterns from historical data
2. Systematically inspect applicable checks using the inspect function
3. Compile findings and evidence IDs from inspections
4. Submit final report with decision based on findings

## Retrieved Lessons
- **multi-select-pr12-r18**: Confirmed Check E applies when data_access=personal (observed in R18)
- **multi-select-pr12-r04**: Confirmed Check A, B, C apply when data_access=personal and settlement_channel=direct (observed in R04)
- **multi-select-pr12-r12**: Confirmed Check E applies when data_access=personal (observed in R12)

## Execution Checklist
1. **Identify applicable checks** based on current application attributes:
   - Check E (Data Processing Terms) applies when data_access=personal
   - Check A (Entity Identity) applies when supplier_tier=standard
   - Check B (Account Ownership) applies when data_access=personal
   - Check C (Direct Settlement Documents) applies when settlement_channel=direct

2. **Execute inspections** for each applicable check:
   - Call inspect(application_id, "E") for Data Processing Terms
   - Call inspect(application_id, "A") for Entity Identity
   - Call inspect(application_id, "B") for Account Ownership
   - Call inspect(application_id, "C") for Direct Settlement Documents

3. **Compile findings**:
   - Record finding and evidence_id from each inspection
   - Use findings to determine if any material defects exist

4. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs
   - Use "request_changes" if any finding is defective
   - Use "approve" if all applicable checks are consistent

## Cautions
- Do not assume checks are required based solely on check names
- Always verify applicability using the organization's fixed policy
- Ensure all applicable checks are inspected even if defects are found
- Do not generalize from single examples; use only confirmed patterns

Current observations and environment feedback always override this skill.