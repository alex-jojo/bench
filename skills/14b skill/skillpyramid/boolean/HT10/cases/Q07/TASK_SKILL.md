# Hotel Policy Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions to select the contract hotel according to the company's policy hierarchy.

## Possible Strategies
Evaluate conditions in strict order (a → b → d → default), with special handling for arrival time (condition d) and transportation type (condition b). Use single-condition-hotel-selector for mapping when conditions are true.

## Retrieved Lessons
- When condition d (arrival ≥22:00) is true, select Yunbo Hotel (condition-d-yunbo-hotel-selector)
- Hechuan Hotel is ruled out for certain scenarios when condition a is true (HT-ht10-h05)
- Condition a maps to Hechuan Hotel when true (HT-HT10-H01)

## Execution Checklist
1. Check if condition a is true (meeting starts <09:00 the day after check-in)
   - False in this case (meeting at 09:10)
2. Check if condition b is true (final intercity leg is train)
   - False in this case (arrived by car)
3. Check if condition d is true (arrival ≥22:00 on check-in date)
   - True in this case (arrival at 23:10)
4. Select corresponding hotel based on first true condition
   - d is true → select Yunbo Hotel
5. If all conditions false, use default hotel selection

## Cautions
- Must evaluate conditions in strict order (a → b → d)
- Transportation type (car vs train) affects condition b evaluation
- Arrival time cutoff is exactly 22:00 on check-in date
- When d is true, ensure no higher-priority condition (a or b) is also true

Current observations and environment feedback always override this skill.