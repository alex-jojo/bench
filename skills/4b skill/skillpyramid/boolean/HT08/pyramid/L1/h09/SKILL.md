---
name: HT-ht08-h09
description: |
  Select hotel based on condition priority and first true condition (a, b, c, d) using the hotel-selection-condition-priority skill.
---

# Hotel Selection Based on Condition Priority

## Purpose
Select the appropriate hotel based on condition priority and first true condition (a, b, c, d) using the hotel-selection-condition-priority skill.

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
1. [reuse skill: hotel-selection-condition-priority | when: condition priority evaluation | provides: hotel selection based on first true condition]
2. The hotel-selection-condition-priority skill evaluates conditions in order: a → b → c → d
3. If condition b (train arrival) is true, select Yunbo Hotel
4. If condition a (meeting before 09:00) is true, select Hechuan Hotel
5. If condition c (three nights) is true, select Songting Hotel
6. If condition d (arrival after 22:00) is true, select Qinglan Hotel
7. If none of the above conditions are true, use the default (Qinglan Hotel)

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
