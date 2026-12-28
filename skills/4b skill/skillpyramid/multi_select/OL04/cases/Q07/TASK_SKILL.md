# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile and policy rules.

## Possible Strategies
Evaluate each fact against catalog entries and policy guidelines to determine applicable sections.

## Retrieved Lessons
- **multi-select-ol04-r04**: Relocation support (e) is required when cross_city_move is true and support_requested is true.
- **multi-select-ol04-r11**: Relocation support (e) is required for cross_city_move, even if support_requested is false.

## Execution Checklist
1. **cross_city_move = true**: Check if relocation support (e) is required despite support_requested = false.
2. **company_equipment = false**: Equipment handover (d) is not required.
3. **normally_remote = false**: Remote access (f) is not required.
4. **support_requested = false**: Relocation support (e) is not required unless policy mandates it for cross_city_move.
5. **cohort_training = false**: Training schedule (c) is not required.
6. **Appointment (a)**: Required for onboarding contact.
7. **Onboarding contact (b)**: Required for onboarding process.

## Cautions
- Policy overrides names; cross_city_move doesn't always require relocation support.
- Verify policy exceptions or untested possibilities.