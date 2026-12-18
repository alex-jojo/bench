---
name: ht-ht08-h13
description: |
  Selects Hechuan Hotel when condition b (train arrival) is true, leveraging the standardized condition evaluation workflow
---

# Hotel Selection for Train Arrival

## Purpose
Selects Hechuan Hotel when the lead guest's intercity leg is a train (condition b), leveraging the standardized condition evaluation workflow.

## When to Use
- When the lead guest arrives by train (condition b = true)
- When the condition evaluation process identifies condition b as the first true condition

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (condition b)
- Condition evaluation results from the condition-evaluation-workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a→b→c are evaluated | provides: first true condition result]
2. If condition b is the first true condition, select **Hechuan Hotel**
3. If condition b is not the first true condition, defer to the shared process's default fallback

## Verification
- Confirm condition b is evaluated as the first true condition
- Validate Hechuan Hotel is selected when condition b is true
- Ensure the condition-evaluation-workflow's evaluation order is respected

## Constraints / Guardrails
- Only applies when condition b is the first true condition
- Relies on the condition-evaluation-workflow's condition evaluation order
- Does not handle hotel selection for other conditions
