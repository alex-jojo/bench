# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a → b → c in priority order using shared policy rules, selecting the first true condition's mapped hotel option.

## Possible Strategies
1. Check if condition a (meeting before 09:00 on check-in day after) is true
2. If false, evaluate condition b (train intercity leg)
3. If false, verify condition c (three consecutive nights)
4. Use default selection if all conditions are false

## Retrieved Lessons
- When condition a is true (meeting at 08:59), Songting Hotel is selected (HT-ht12-h20)
- First visit (e), three-night stay (c), and arrival after 22:00 (d) all true would normally select Qinglan Hotel (HT-ht12-h14), but condition a takes priority
- Train intercity leg (b) would select Songting Hotel if a is false (HT-ht12-h15)
- Must exclude Songting Hotel when condition a is true but other conditions apply (HT-ht12-h17)

## Execution Checklist
1. Verify condition a: Meeting starts at 08:59 (true)
2. Check condition b: Arrival by intercity coach (false)
3. Confirm condition c: 3 consecutive nights (true)
4. Apply priority order: Condition a is first true
5. Select Songting Hotel as per condition a priority

## Cautions
- Condition priority order is critical: a > b > c
- Arrival by coach (not train) affects condition b evaluation
- Even if e, c, d are true, condition a takes precedence
- Ensure no conflicting conditions override the priority sequence

Current observations and environment feedback always override this skill.