# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on trip conditions and company policy using a structured evaluation of conditions a, b, c, and default logic involving e and d.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence
2. If all false, apply default logic using e (first visit) and d (arrival time)
3. Override default when e = true (first visit) per HT-ht08-h17

## Retrieved Lessons
- When e = true (first visit), select **Hechuan Hotel** regardless of other conditions (HT-ht08-h17)
- Condition evaluation must follow strict order: a → b → c (framework)
- Arrival time after 22:00 (d = true) influences default selection

## Execution Checklist
- Confirm lead guest is visiting for first time (e = true)
- Verify arrival time is 23:10 (after 22:00 cutoff, d = true)
- Check conditions a, b, c are all false
- Apply HT-ht08-h17 override for first-time visitors

## Cautions
- Do not select Songting Hotel when a = true (hotel-selection-a)
- Ensure strict condition evaluation order (a → b → c)
- Default logic depends on both e and d when a,b,c are false
- Arrival by car (b = false) excludes train-specific logic (HT-ht08-h01)

Current observations and environment feedback always override this skill.