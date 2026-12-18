# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (three consecutive nights) in order of priority, then applying task-specific hotel mappings.

## Possible Strategies
1. Evaluate conditions in strict priority order: a → b → c → default
2. For this scenario:
   - Condition a: Meeting starts at 08:59 (strictly before 09:00) → true
   - Condition b: Arriving by intercity coach (not train) → false
   - Condition c: 3 consecutive nights → true
3. Since condition a is the first true condition, apply its mapped hotel (Qinglan Hotel)

## Retrieved Lessons
- Condition a (early meeting) maps to Qinglan Hotel (HT-ht02-h16)
- Train arrival (condition b) maps to Hechuan Hotel (HT-ht02-h10)
- Three consecutive nights (condition c) maps to Hechuan Hotel (HT-ht02-h03)
- First-time group visits (e+f=true) default to Hechuan Hotel (HT-ht02-h15)

## Execution Checklist
1. Verify meeting starts before 09:00 (08:59) → condition a is true
2. Confirm arrival by coach (not train) → condition b is false
3. Check 3 consecutive nights → condition c is true
4. Since condition a is the first true condition, select Qinglan Hotel

## Cautions
- Strictly follow a → b → c evaluation order
- Coach arrival (b=false) and 21:59 arrival time (d=false) do not override condition a
- Ensure no other conditions (b, c) are evaluated after a is true
- The default option is only used when all conditions a, b, c are false

Current observations and environment feedback always override this skill.