# Onboarding Letter Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select catalog sections for an onboarding letter based on employee attributes and policy rules.

## Possible Strategies
1. Check if relocation support (e) is required despite support_requested being true. Policy may require it when support is requested, but evidence shows it's not needed here.
2. Identify sections based on employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
3. Use policy rules to determine which sections always apply, never apply, or depend on facts.

## Retrieved Lessons
- Relocation support (e) may not be required if cross_city_move is false (retrieved from multi-select-ol04-r05)
- Onboarding contact (b) is always required for letter preparation (retrieved from multi-select-ol04-r12)
- Appointment (a) is needed for scheduling onboarding processes (retrieved from multi-select-ol04-r12)

## Execution Checklist
- [ ] Add "Appointment" (a) for onboarding scheduling
- [ ] Add "Onboarding contact" (b) for communication
- [ ] Do not add "Training schedule" (c) because cohort_training is false
- [ ] Do not add "Equipment handover" (d) because company_equipment is false
- [ ] Do not add "Relocation support" (e) because cross_city_move is false
- [ ] Do not add "Remote access" (f) because normally_remote is false
- [ ] Do not add "Referral award" (x) or "Anniversary benefit" (y) as they are unrelated to letter preparation

## Cautions
- Policy may require relocation support (e) when support_requested is true, but evidence shows it's not needed here
- Always verify section applicability with policy rules before adding
- Do not assume section requirements based on option names alone
- Current observations and environment feedback always override this skill