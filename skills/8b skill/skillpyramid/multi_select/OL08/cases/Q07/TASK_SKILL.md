# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required section IDs for onboarding based on employee attributes and company policy

## Possible Strategies
1. Check cross_city_move flag which is true
2. Require relocation support (e) due to cross-city move
3. Require onboarding contact (b) for cross-city moves
4. Verify other flags (company_equipment, support_requested, normally_remote) are false

## Retrieved Lessons
- Cross-city moves always require relocation support (e) regardless of support_requested status
- Onboarding contact (b) is mandatory for cross-city moves
- Equipment handover (d) is only required if company_equipment is true
- Appointment (a) is always required for onboarding

## Execution Checklist
- Check cross_city_move flag
- Add section e (Relocation support)
- Add section b (Onboarding contact)
- Add section a (Appointment)
- Verify no other flags require additional sections

## Cautions
- Do not assume section requirements based on flag names
- Policy may require sections even if attributes are false
- Submit only required sections in any order

Current observations and environment feedback always override this skill.