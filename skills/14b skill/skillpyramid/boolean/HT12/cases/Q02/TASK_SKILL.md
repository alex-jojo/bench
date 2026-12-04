# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip based on conditions a-f, using standardized evaluation logic with instance-specific mappings.

## Possible Strategies
Evaluate conditions a→b→c→d→e→f in priority order. Select the first true condition's mapped hotel or default. For this case, condition a (early meeting) is true, so the hotel mapped to a is selected.

## Retrieved Lessons
- **HT-ht12-h12**: When condition a (early meeting) is true, Songting Hotel is selected.
- **standardized-condition-evaluation**: Conditions must be evaluated in strict order (a→b→c→d→e→f).
- **HT-ht12-h14**: If d (late arrival) and e (first visit) are true, Qinglan Hotel is excluded.

## Execution Checklist
1. Parse trip details for key facts:
   - a: Meeting starts before 09:00 on morning after check-in (true, 08:30)
   - e: First visit to destination (true)
   - f: At least two travelers (true)
   - d: Arrival at or after 22:00 on check-in date (false, 19:30)
2. Evaluate conditions in priority order:
   - a is true → select hotel mapped to a (Songting Hotel)
3. Apply default only if all conditions are false (not needed here)

## Cautions
- Ensure arrival time is interpreted as local time (19:30 is before 22:00, so d = false)
- Verify train vs. non-train travel for condition b (not needed here, as a is true)
- Confirm three-night minimum for condition c (not applicable here, stay is one night)

Current observations and environment feedback always override this skill.