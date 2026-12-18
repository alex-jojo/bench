# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the first true condition from a (meeting time), b (train arrival), or c (consecutive nights), defaulting to the remaining option if all are false.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). If true, select Qinglan Hotel.
2. Verify train arrival (condition b). If true, select Hechuan Hotel.
3. Confirm three+ consecutive nights (condition c). If true, select Hechuan Hotel.
4. If all conditions are false, use the default option.

## Retrieved Lessons
- **HT-ht02-h10**: Prioritize Hechuan Hotel for train arrivals (condition b = true).
- **HT-ht02-h14**: Hechuan Hotel is selected for first-time group visits (e = true, f = true).
- **hotel-selection-based-on-condition-evaluation**: Conditions must be evaluated in strict order (a → b → c → default).

## Execution Checklist
- **Check condition a**: Meeting starts at 09:10 → **false** (09:10 is not before 09:00).
- **Check condition b**: Arriving via intercity train → **true** (b = true for train).
- **Check condition c**: 5 consecutive nights → **true** (but b is evaluated first).
- **Default**: Only used if all conditions are false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default).
- The lead guest is traveling alone (f = false), so group visit rules (e.g., HT-ht02-h14) do not apply.
- Arrival time (23:10) affects condition d (arrival after 22:00), but this is not a selection criterion.

Current observations and environment feedback always override this skill.