# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with cross-city moves and relocation support requests.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as mandatory components
2. Add section d (Equipment handover) due to cross_city_move being true
3. Add section e (Relocation support) due to support_requested being true
4. Include section x (Referral award) as a default addition per policy
5. Exclude sections c (Training schedule), f (Remote access), and y (Anniversary benefit) as they don't align with the provided facts

## Retrieved Lessons
- From onboarding-section-selection-based-on-facts: Always include a, b, and x; add d for cross-city moves and e for relocation support
- From multi-select-ol06-r16: Cross-city moves require relocation support (e) and equipment handover (d) despite conflicting reward data
- From multi-select-ol06-r05: Appointment (a) and onboarding contact (b) are mandatory regardless of other conditions

## Execution Checklist
- add_section("a") - Appointment (mandatory)
- add_section("b") - Onboarding contact (mandatory)
- add_section("d") - Equipment handover (cross_city_move = true)
- add_section("e") - Relocation support (support_requested = true)
- add_section("x") - Referral award (default inclusion)

## Cautions
- Do not include section c (Training schedule) as cohort_training is false
- Verify section d (Equipment handover) is required despite conflicting reward data
- Ensure section e (Relocation support) is included despite lack of explicit policy linkage
- Avoid adding section y (Anniversary benefit) without clear policy justification

Current observations and environment feedback always override this skill.