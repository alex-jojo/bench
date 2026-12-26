# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's travel method (train) and arrival time, ensuring alignment with the company's policy.

## Possible Strategies
Evaluate the lead guest's intercity travel method (train) and arrival time. If the arrival is after 22:00, prioritize the train-arrival-to-yunbo-hotel rule. If the lead guest arrives by train (condition b is true), delegate to the train-arrival-to-yunbo-hotel skill.

## Retrieved Lessons
- **HT-ht08-h18**: When condition b (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill.
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel specifically when the lead guest arrives by train.
- **HT-ht08-h13**: Delegate hotel selection to the validated rule for train arrivals when condition b is true.

## Execution Checklist
1. Check if the lead guest arrives by train (condition b is true). 
   - The lead guest arrives by train (confirmed in the task instruction).
2. If condition b is true, delegate to [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection].
3. Verify that the train-arrival-to-yunbo-hotel skill is used, resulting in Yunbo Hotel selection.
4. Confirm the arrival time (23:10) is after 22:00, which aligns with condition d (arrival at or after 22:00), but condition b takes precedence as it is the first true condition.

## Cautions
- Ensure the lead guest's arrival time is correctly evaluated against the 22:00 cutoff.
- Verify that the travel method is accurately identified as a train.
- If the lead guest's first visit status (e) or group size (f) changes, re-evaluate the conditions.
- The train-arrival-to-yunbo-hotel skill must be used when condition b is true, overriding other conditions.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: train-arrival-to-yunbo-hotel | when: the workflow needs train-arrival-to-yunbo-hotel | provides: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true), ensuring consistent application of the validated rule for train arrivals.]