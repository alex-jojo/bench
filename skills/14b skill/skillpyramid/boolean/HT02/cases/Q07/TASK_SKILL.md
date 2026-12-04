# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in sequence to select the correct contract hotel from four options, using the first true condition or a default if all are false.

## Possible Strategies
1. Parse trip facts into condition variables (a-f)
2. Evaluate conditions in order: a → b → c
3. Map first true condition to corresponding hotel
4. Use default if all conditions are false

## Retrieved Lessons
- When condition **a** (meeting before 09:00) is true, select **Qinglan Hotel** (HT-ht02-h05).
- When **a**, **d**, and **e** are true, avoid **Songting Hotel** (HT-ht02-h12).
- If **a** is true, prioritize it over other conditions (HT-ht02-h05).
- Default hotel selection applies when all conditions are false (HT-ht02-h08).

## Execution Checklist
1. Check if **a** is true: meeting starts strictly before 09:00 on the day after check-in.
   - In this case: Meeting at 08:59 → **a is true**
2. If **a** is true, select **Qinglan Hotel** (per HT-ht02-h05).
3. If **a** is false, check **b**: final intercity leg by train (not coach, flight, or car).
   - Here: Arrival by intercity coach → **b is false**
4. If **b** is false, check **c**: booking covers ≥3 consecutive nights.
   - Here: 3 nights → **c is true** (but **a** was already true)
5. If all conditions are false, use the default hotel (not specified in task).

## Cautions
- **a** takes precedence over other conditions.
- **b** is only true for train arrivals (not coaches, flights, or cars).
- **d** (arrival ≥22:00) and **e** (first visit) may influence other conditions but are not evaluated here.
- Default hotel mapping is unclear; assume it's not **Songting Hotel** in cases where **a** is true (HT-ht02-h12).

Current observations and environment feedback always override this skill.