# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier review based on settlement attributes (channel, region), data access, and tier classification.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical trajectories
2. Execute inspections for each applicable check
3. Compile findings and evidence from inspections
4. Submit final report with decision

## Retrieved Lessons
- From multi-select-pr07-r03: 
  - Check C applies only when settlement_channel is direct
  - Check D applies when settlement_channel is platform
  - Check E applies when data_access is personal
  - Check F applies when onsite_service is true
- From multi-select-pr07-r04:
  - Check B applies when settlement_channel is platform AND data_access is none
  - Check A may apply based on supplier_tier (premium in R04)
- From multi-select-pr07-r17:
  - Check B may apply when supplier_tier is premium
  - Check E may apply when data_access is not none

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - Check B: If settlement_channel=platform AND data_access=none
   - Check D: If settlement_channel=platform
   - Check A: If supplier_tier=premium (unconfirmed rule)
   - Check E: If data_access=personal (unconfirmed rule)
   - Check C: If settlement_channel=direct
   - Check F: If onsite_service=true

2. **Execute inspections** for applicable checks:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Record findings and evidence_ids from successful inspections

3. **Compile report**:
   - Include only checks with confirmed applicability
   - Use findings and evidence_ids from inspections
   - Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Check A and B applicability rules are unconfirmed for standard tier
- Check E applicability for data_access=none is unconfirmed
- Do not assume check applicability based solely on check names
- Ensure all applicable checks are inspected even if material defects are found

Current observations and environment feedback always override this skill.