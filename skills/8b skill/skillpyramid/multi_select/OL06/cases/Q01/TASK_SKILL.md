# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with no active flags.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as defaults
2. Add section x (Referral award) as a mandatory inclusion per policy
3. Exclude all other sections since all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are explicitly false

## Retrieved Lessons
- The policy requires sections a and b for all onboarding workflows
- Section x (Referral award) is always included regardless of attributes
- Other sections (c, d, e, f) have conditional requirements that are not met in this scenario

## Execution Checklist
- add_section("a") - Appointment (always required)
- add_section("b") - Onboarding contact (always required)
- add_section("x") - Referral award (always required)
- submit() - Finalize selection when all required sections are added

## Cautions
- Do not include sections c, d, e, or f as their conditions are not met
- Verify all flags are explicitly false before excluding sections
- The policy may have untested rules for sections x and y, but x is explicitly required

Current observations and environment feedback always override this skill.