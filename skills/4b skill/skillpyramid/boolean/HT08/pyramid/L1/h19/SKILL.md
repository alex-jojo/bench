---
name: HT-ht08-h19
description: |
  Select Hechuan Hotel when the lead guest's first meeting starts before 09:00 on the day after check-in and this is their first visit to the city.
---

# HT-ht08-h19: Hotel Selection for Early Meeting and First Visit

## Purpose
Select Hechuan Hotel when the lead guest's first meeting starts before 09:00 on the day after check-in and this is their first visit to the city.

## When to Use
- When evaluating hotel selection based on business trip conditions
- When the lead guest's meeting time and first visit status meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition e (first visit)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)

## Workflow
1. [reuse skill: hotel-selection-condition-priority | when: conditions a, b, c, d | provides: hotel selection based on first true condition]
2. If condition a (meeting before 09:00) is true, select Hechuan Hotel
3. If condition b (train arrival) is true, select Yunbo Hotel
4. If condition c (three nights) is true, select Songting Hotel
5. If condition d (arrival after 22:00) is true, select Qinglan Hotel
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
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
