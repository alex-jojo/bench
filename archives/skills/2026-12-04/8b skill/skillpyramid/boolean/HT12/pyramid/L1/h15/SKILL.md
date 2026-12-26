---
name: HT-ht12-h15
description: |
  Select Songting Hotel when train intercity leg (condition b) is the first true condition in a → b → c priority sequence using condition-priority-enforcement
---

# Hotel Selection for Train Intercity Leg

## Purpose
Assign Songting Hotel when the lead guest's intercity leg is a train (condition b) and no higher-priority condition (a) is met

## When to Use
When selecting a hotel for a trip where the lead guest arrives via train and condition b is the first true condition in the evaluation order

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a, b, c | provides: condition priority result]
2. If the first true condition is b (train intercity leg), select **Songting Hotel**
3. If condition a is true, use its associated hotel (not Songting Hotel)
4. If condition c is true but a/b are false, use default hotel selection

## Verification
Confirm Songting Hotel is selected only when condition b is the first true condition in the a → b → c evaluation sequence

## Constraints / Guardrails
- Strict priority order: a > b > c
- Only applies when condition b is the first true condition
- Does not override hotel selection for condition a

## Output
Hotel selection result based on condition priority evaluation
