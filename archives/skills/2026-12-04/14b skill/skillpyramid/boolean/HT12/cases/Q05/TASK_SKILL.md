# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in priority order to select the correct contract hotel from four options, using standardized evaluation logic.

## Possible Strategies
1. Parse trip details to determine condition truth values
2. Evaluate conditions in priority order (a→b→c→d→e→f)
3. Map true condition to corresponding hotel using predefined mappings
4. Apply default hotel if no conditions are true

## Retrieved Lessons
- **HT-ht12-h14**: Exclude Qinglan Hotel when both d (late arrival) and e (first visit) are true
- **HT-ht12-h15**: Map condition c (3+ nights) directly to Songting Hotel
- **standardized-condition-evaluation**: Strict sequential evaluation of conditions a→b→c→d→e→f

## Execution Checklist
1. Determine condition truth values:
   - a: Meeting starts before 09:00? (False - 09:30)
   - b: Final intercity leg is train? (False - flight + taxi)
   - c: 3+ consecutive nights? (True)
   - d: Arrival ≥22:00 on check-in date? (False - 19:30)
   - e: First visit to city? (True)
   - f: At least two people? (False - solo traveler)

2. Evaluate conditions in priority order:
   - a is false → check b
   - b is false → check c
   - c is true → select mapped hotel (Songting Hotel)

3. Apply special rules:
   - Since c is true, evaluation stops here
   - HT-ht12-h14 exclusion (Qinglan) does not apply as d is false

4. Final selection:
   - Songting Hotel (mapped to condition c)

## Cautions
- Always follow strict condition priority order (a→b→c→d→e→f)
- Verify time thresholds (e.g., 09:00, 22:00) are interpreted correctly
- Confirm condition-to-hotel mappings are instance-specific
- Default hotel only applies when all conditions are false

Current observations and environment feedback always override this skill.