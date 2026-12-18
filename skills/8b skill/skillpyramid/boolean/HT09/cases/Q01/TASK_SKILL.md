# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c in order and applying the first true condition's mapping.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence.
2. Map the first true condition to the corresponding hotel using policy rules.
3. Default to the fallback option if no conditions apply.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** Selects **Yunbo Hotel** when true (HT-ht09-h07).
- **Condition b (train arrival):** Selects **Qinglan Hotel** when true (ht-ht09-h01).
- **Condition c (three consecutive nights):** Not applicable here (trip covers one night).
- **Default logic:** Applies only if all conditions a, b, c are false.

## Execution Checklist
1. **Check condition a:** The first meeting is at 08:45 (before 09:00) → **a = true**.
2. **Map condition a to hotel:** Select **Yunbo Hotel** as per HT-ht09-h07.
3. **Verify no conflicting conditions:** b (flight, false), c (one night, false), d (arrival at 20:40, false), e (visited before, false), f (single traveler, false).
4. **Final selection:** **Yunbo Hotel** is the correct choice based on the first true condition.

## Cautions
- Ensure condition a is evaluated first, as it takes priority.
- Avoid using default logic if any condition (a, b, c) is true.
- Confirm that the lead guest's intercity leg (flight) and single-traveler status correctly invalidate conditions b and f.

Current observations and environment feedback always override this skill.