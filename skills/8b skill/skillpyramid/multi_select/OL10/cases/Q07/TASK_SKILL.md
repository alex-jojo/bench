# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including the correct sections based on employee attributes and reference data, then submit the completed draft.

## Possible Strategies
1. Evaluate cross_city_move flag to determine required relocation sections
2. Always include position/start_date and contact information sections
3. Map reference data fields to section requirements
4. Verify all fields are correctly populated before submission

## Retrieved Lessons
- Cross-city moves require relocation sections (d and e) even if support_requested is false
- Position and contact information (sections a and b) are always required
- Handover details (section d) are needed for cross-city moves
- Relocation contact/deadline (section e) is required when cross_city_move is true
- Training and equipment sections are excluded when their respective flags are false

## Execution Checklist
1. Check cross_city_move flag value (true in this case)
2. Write section a with position and start_date from reference
3. Write section b with contact name and email from reference
4. Write section d with handover method and date from reference
5. Write section e with relocation contact and deadline from reference
6. Verify all fields match reference data
7. Call submit() when all required sections are included

## Cautions
- Do not include sections c (training) or f (benefit) when their flags are false
- Ensure all fields are correctly mapped from reference data
- Avoid duplicate sections by strictly following attribute-based inclusion rules
- Reserve one call for submit() after verifying all sections

Current observations and environment feedback always override this skill.