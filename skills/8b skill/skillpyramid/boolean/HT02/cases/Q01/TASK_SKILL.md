# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (three nights) in priority order. If all are false, use the default option.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a)
2. Verify arrival via train (condition b)
3. Confirm three consecutive nights (condition c)
4. Use default if all conditions are false

## Retrieved Lessons
- When condition a is true (meeting at 08:30), select Qinglan Hotel (HT-ht02-h16)
- When condition b is true (train arrival) but a is false, select Hechuan Hotel (HT-ht02-h10)
- For first-time group visits (e and f true), use Hechuan Hotel as default (HT-ht02-h15)

## Execution Checklist
- Check if meeting starts strictly before 09:00 (08:30 → true)
- Confirm arrival via train (high-speed train → b = true)
- Verify three consecutive nights (3 nights → c = true)
- Evaluate conditions in order: a → b → c → default
- Select Qinglan Hotel when condition a is first true

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default)
- Train arrival (condition b) only applies to train-based intercity travel
- First-time visits (condition e) are secondary to a/b/c
- Ensure arrival time (19:30) is before 22:00 (d = false)

Current observations and environment feedback always override this skill.