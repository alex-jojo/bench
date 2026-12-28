---
name: hotel-selection-condition-priority
description: |
  Select hotel based on first true condition (a, b, c) in order. If condition b (train arrival) is true, choose Yunbo Hotel. If condition a (meeting before 09:00) is true, choose Hechuan Hotel.
---

# Hotel Selection by Condition Priority

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c) in order. If condition b (train arrival) is true, choose Yunbo Hotel. If condition a (meeting before 09:00) is true, choose Hechuan Hotel. Default is Qinglan Hotel if none apply.

## When to Use
- When evaluating hotel selection based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
1. Evaluate conditions in order: a → b → c → d
2. [reuse skill: hotel-selection-condition-priority | when: condition b (train arrival) | provides: Yunbo Hotel selection]
3. [reuse skill: hotel-selection-condition-priority | when: condition a (meeting before 09:00) | provides: Hechuan Hotel selection]
4. [reuse skill: hotel-selection-condition-priority | when: condition c (three nights) | provides: Songting Hotel selection]
5. [reuse skill: hotel-selection-condition-priority | when: condition d (arrival after 22:00) | provides: Qinglan Hotel selection]
6. If none of the above conditions are true, use the default (Qinglan Hotel)

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c) or default (Qinglan Hotel)
