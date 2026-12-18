# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the required section IDs for onboarding based on employee attributes and policy rules, ensuring no duplicates or omissions.

## Possible Strategies
1. Evaluate cross_city_move status for relocation support (e)
2. Check company_equipment status for equipment handover (d)
3. Assess normally_remote status for remote access configuration (f)
4. Verify support_requested for relocation support necessity (e)

## Retrieved Lessons
- **Relocation Support (e):** Required when `cross_city_move` is true (confirmed by policy and trajectory reward)
- **Equipment Handover (d):** Mandatory when `company_equipment` is true (explicit policy requirement)
- **Remote Access (f):** Required when `normally_remote` is true (policy alignment with remote work status)
- **Appointment (a) and Onboarding Contact (b):** Always required for onboarding (confirmed by policy and trajectory evidence)

## Execution Checklist
1. Add section 'e' (Relocation support) - Required for cross-city move
2. Add section 'd' (Equipment handover) - Required for company-issued equipment
3. Add section 'f' (Remote access) - Required for normally remote work
4. Add section 'a' (Appointment) - Mandatory for onboarding
5. Add section 'b' (Onboarding contact) - Always required

## Cautions
- Do not assume requirements based on option names; strictly follow policy-based dependencies
- Verify all five facts even if some appear irrelevant
- Ensure no duplicates or omissions in the final draft

Current observations and environment feedback always override this skill.