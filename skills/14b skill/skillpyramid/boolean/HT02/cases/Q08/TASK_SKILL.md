# Hotel Selection Based on Condition d (Arrival After 22:00)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel when the lead guest arrives at or after 22:00 on the check-in date (condition d), and this is the first true condition in the evaluation sequence.

## Possible Strategies
Evaluate conditions a→b→c→d→e→f in strict order. If condition d is the first true condition, select Yunbo Hotel as per the retrieved skill ht-ht02-h17.

## Retrieved Lessons
- **ht-ht02-h17**: Selects Yunbo Hotel when condition d is the first true condition in the evaluation sequence.
- **core-condition-evaluation-logic**: Ensures conditions are evaluated in strict order a→b→c→d→e→f.

## Execution Checklist
1. Confirm the lead guest arrives at or after 22:00 on the check-in date (condition d is true).
2. Verify that conditions a, b, and c are explicitly false:
   - a is false (meeting starts at 09:10, which is after 09:00).
   - b is false (arrival by car, not train).
   - c is false (only 2 consecutive nights).
3. Since condition d is the first true condition, select **Yunbo Hotel**.

## Cautions
- Ensure the evaluation order is strictly followed (a→b→c→d→e→f).
- A 2-night stay disqualifies condition c.
- Car arrival disqualifies condition b.
- Condition e (first visit) is true but does not override condition d since d is evaluated earlier.

Current observations and environment feedback always override this skill.