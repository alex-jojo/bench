# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (train arrival), c (consecutive nights) in sequence. Select the first true condition's mapped hotel. If all false, use default.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true
2. If a is false, check condition b (train arrival)
3. If b is false, check condition c (3 consecutive nights)
4. If all false, use default hotel (Qinglan Hotel)

## Retrieved Lessons
- When condition a is true (meeting before 09:00), select Hechuan Hotel (ht-ht05-h11)
- When condition b is true (train arrival), select Yunbo Hotel (HT-ht05-h16)
- Conditions must be evaluated in strict order: a → b → c → d → e → f
- Meeting time (a) takes precedence over train arrival (b) and other factors

## Execution Checklist
- Verify meeting time: 08:30 (condition a is true)
- Confirm train arrival: high-speed train (condition b is true)
- Check stay duration: 3 consecutive nights (condition c is true)
- Arrival time: 19:30 (condition d is false)
- First visit: true (condition e is true)
- Group size: 2 people (condition f is true)

## Cautions
- Condition a takes precedence over all other conditions
- Train arrival (b) only overrides if a is false
- Meeting time (a) is the highest priority factor
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f)

Current observations and environment feedback always override this skill.