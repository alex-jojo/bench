# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the first true condition in the evaluation hierarchy, specifically when the lead guest's final intercity leg is a train.

## Possible Strategies
Evaluate the six conditions in sequence (a, b, c, d, e, f). If condition b (train arrival) is true, select the hotel based on that condition. Otherwise, use the default.

## Retrieved Lessons
- HT-ht04-h03: Delegates hotel selection to a shared condition-evaluation process when the lead guest's final intercity leg is a train.
- HT-ht04-h18: Delegates hotel selection to condition-evaluation-hotel-selection when the lead guest's final intercity leg is a train.
- condition-evaluation-hotel-selection: Evaluates six conditions in sequence to determine the appropriate hotel contract.

## Execution Checklist
1. Check if the lead guest's final intercity leg is a train (condition b is true).
2. If condition b is true, evaluate the six conditions in order (a, b, c, d, e, f).
3. Apply the first true condition's hotel rule.
4. If all conditions are false, select the default hotel (fourth option).

## Cautions
- Ensure conditions are evaluated in the correct order (a, b, c, d, e, f).
- Verify that the hotel selection aligns with the company's travel policy.
- Confirm that the first true condition is applied, even if other conditions may also be true.