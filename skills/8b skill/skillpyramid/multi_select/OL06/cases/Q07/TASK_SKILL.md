# Onboarding Section Selection for Cross-City Moves

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees with cross-city moves using fact-driven rules.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as defaults
2. Add section d (Equipment handover) due to cross_city_move being true
3. Add section e (Relocation support) because cross_city_move is true
4. Exclude sections c, f, x, and y as they don't meet specific conditions

## Retrieved Lessons
- From "onboarding-section-selection-based-on-facts": 
  - Cross_city_move triggers relocation support (e)
  - Always include appointment (a) and onboarding contact (b)
- From "multi-select-ol06-r16": 
  - Cross_city_move necessitates equipment handover (d)
  - Relocation support (e) is required for cross-city moves regardless of support_requested status

## Execution Checklist
1. Add section a (Appointment) - Required for all onboarding workflows
2. Add section b (Onboarding contact) - Mandatory for new hires
3. Add section d (Equipment handover) - Required for cross-city moves
4. Add section e (Relocation support) - Required for cross-city moves
5. Verify no other sections are added (c, f, x, y)

## Cautions
- Avoid adding sections not explicitly tied to cross_city_move or other facts
- Do not include sections x or y without clear policy justification
- Follow the exact conditions from the merged policy rules

Current observations and environment feedback always override this skill.