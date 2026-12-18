# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions, including arrival time, transportation method, group size, and meeting schedule.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three-night stay) in order.
2. If none are true, apply default logic based on arrival time (d) and group size (f).

## Retrieved Lessons
- HT-ht09-h05: If arrival is after 22:00 (d = true) and group size ≥2 (f = true), select Songting Hotel.
- HT-ht09-h07: If meeting starts before 09:00 (a = true), select Yunbo Hotel.
- condition-to-hotel-selector: Sequential evaluation of a → b → c with default fallback.

## Execution Checklist
1. **Check condition a**: Meeting starts at 14:00 (after 09:00) → **false**.
2. **Check condition b**: Lead guest arrived via flight (not train) → **false**.
3. **Check condition c**: Trip covers one night (not three) → **false**.
4. **Default logic**: 
   - Arrival at 20:40 (before 22:00) → **d = false**.
   - Group size = 3 (≥2) → **f = true**.
   - Since d = false and f = true, default logic applies.
5. **Select hotel**: Based on remaining conditions, **Hechuan Hotel** is the default option.

## Cautions
- Ensure accurate interpretation of arrival time cutoffs (22:00) and transportation type (flight vs train).
- Default logic may vary based on unlisted factors, but Hechuan Hotel is the fallback when conditions a, b, c are false and d/f do not trigger specific rules.

Current observations and environment feedback always override this skill.