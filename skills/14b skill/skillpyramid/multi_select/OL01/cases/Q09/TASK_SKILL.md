# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
1. Always include section a (Appointment) for all new hires
2. Include section e (Relocation support) if both support_requested and cross_city_move are true
3. Exclude other sections unless explicitly required by policy rules

## Retrieved Lessons
- The "onboarding-section-selection-policy" confirms that section a is always required and section e is conditionally required when both support_requested and cross_city_move are true.
- Provisional skills like "multi-select-ol01-r15" indicate that cross_city_move = true correlates with certain sections, but support_requested = true is the key trigger for relocation support.

## Execution Checklist
1. Add section a (Appointment) first as it is always required
2. Check if support_requested and cross_city_move are both true
   - If yes, add section e (Relocation support)
3. Do not add any other sections as they are not conditionally required by the current facts
4. Submit the draft containing sections a and e

## Cautions
- Do not assume section requirements based solely on section names
- Follow policy rules strictly even if they contradict intuitive expectations
- Sections x and y are policy-driven inclusions but not triggered by the current facts

Current observations and environment feedback always override this skill.