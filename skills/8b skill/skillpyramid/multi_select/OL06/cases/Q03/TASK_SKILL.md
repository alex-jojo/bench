# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with known company equipment status.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as foundational onboarding elements
2. Add section d (Equipment handover) when company_equipment is true (confirmed by current profile)
3. Include section x (Referral award) as a mandatory addition per policy rules
4. Exclude sections c, e, f, y as their conditions are not met

## Retrieved Lessons
- The policy explicitly requires sections a and b for all onboarding workflows
- Section d is mandated when company_equipment is true (current profile)
- Section x is always included as a default benefit
- Sections c, e, f, y are excluded due to unmet conditions

## Execution Checklist
- add_section("a") - Always required for onboarding
- add_section("b") - Mandatory contact establishment
- add_section("d") - Equipment handover required with company_equipment=true
- add_section("x") - Referral award as mandated policy
- submit() - Finalize when all required sections are added

## Cautions
- Do not include sections c, e, f, y without explicit policy justification
- Verify company_equipment status before adding section d
- Ensure no duplicate sections are added
- Follow the exact conditions from the merged policy rules

Current observations and environment feedback always override this skill.