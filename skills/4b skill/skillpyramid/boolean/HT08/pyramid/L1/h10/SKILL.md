---
name: HT-ht08-h10
description: |
  **Skill:**
---

**Skill:**  
Select hotel based on first true condition (a, b, c, d) in order using the hotel-selection-condition-priority skill. If none apply, default to Qinglan Hotel.

# Hotel Selection with Condition Priority

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d) in order, delegating to the hotel-selection-condition-priority skill for condition evaluation.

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
1. [reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: condition-based hotel choice]
2. If the hotel is selected by the reused skill, apply the result.
3. If no condition is true, default to Qinglan Hotel.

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
