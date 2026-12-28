---
name: HT-ht01-h10
description: |
  Determines the correct hotel based on the first true condition in the evaluation sequence, with a reuse reference to the train-arrival-specific hotel selection rule.
---

# Hotel Selection Based on First True Condition

## Purpose
Determine the correct hotel by evaluating conditions in order, with a specific reuse of the train-arrival hotel selection rule.

## When to Use
When the lead guest's meeting time, arrival time, and trip details meet the criteria for any of the conditions (a, b, c, d, e, f), in order of priority.

## Inputs / Expected Context
- Condition a: meeting before 09:00 on the day after check-in
- Condition b: train arrival (final intercity leg is a train)
- Condition c: at least three consecutive nights
- Condition d: arrival after 22:00 on check-in date
- Condition e: first visit to destination
- Condition f: at least two people on trip

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition a is true | provides: Qinglan Hotel]  
[reuse skill: HT-ht01-h16 | when: condition c is true | provides: Hechuan Hotel]  
[reuse skill: HT-ht01-h04 | when: condition d is true | provides: Songting Hotel]  

## Verification
Confirm that the first true condition in the evaluation sequence is applied, and the corresponding hotel is selected.

## Constraints / Guardrails
- Conditions are evaluated in order: a → b → c → d → e → f.
- Overrides: If condition b is true, it takes precedence over a, even if a is also true.
- Assumes no conflicting rules from other conditions.

## Output
The hotel selected based on the first true condition in the evaluation sequence.
