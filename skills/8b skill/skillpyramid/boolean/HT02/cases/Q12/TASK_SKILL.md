# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on condition evaluation priority for business trip itineraries. Evaluates conditions a (early meeting), b (train arrival), and c (consecutive nights) in order. Uses the first true condition to select the hotel. If all are false, uses the default option.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 on the check-in day (condition a)
2. Verify arrival via train (condition b)
3. Confirm three consecutive nights (condition c)
4. Use default if all conditions are false

## Retrieved Lessons
- Condition a (early meeting) maps to Qinglan Hotel
- Condition b (train arrival) maps to Hechuan Hotel
- Condition c (three consecutive nights) maps to Hechuan Hotel
- Default selection is used when all conditions are false

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **True**
   - Select **Qinglan Hotel** (condition a is prioritized)
2. **Verify condition b**: Arrival via intercity train → **True** (but condition a already triggered)
3. **Confirm condition c**: 5 consecutive nights → **True** (but condition a already triggered)
4. **Default**: Only used if all conditions are false

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default)
- Arrival time (d) and first visit (e) are not part of the primary conditions
- Single traveler (f = false) affects default selection logic
- Always confirm the first true condition in the evaluation sequence

Current observations and environment feedback always override this skill.