# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting material evidence, and submitting a report with approval or change request decision.

## Possible Strategies
1. Evaluate attribute combinations to identify applicable checks (A-F)
2. Inspect each applicable check using material handles
3. Compile findings with evidence IDs
4. Submit report with approval or request_changes decision

## Retrieved Lessons
- Checks depend on at most two attributes:
  - A: Always required
  - B: Required if settlement_region=overseas
  - C: Required if settlement_channel=direct
  - D: Required if settlement_channel=platform
  - E: Required if data_access=personal or supplier_tier=premium
  - F: Required if onsite_service=true

## Execution Checklist
1. Inspect check A (Entity Identity) using material handle M1
2. Inspect check B (Account Ownership) using material handle M2
3. Inspect check D (Platform Payment Authorization) using material handle M4
4. Inspect check F (Onsite Staff Credentials) using material handle M6
5. Compile findings from inspections
6. Submit report with decision based on findings

## Cautions
- Policy dependencies may not align with attribute names
- Fixed policy requires strict adherence to attribute combinations
- Material quality does not affect check applicability
- Complete all applicable checks even if defects are found

Current observations and environment feedback always override this skill.