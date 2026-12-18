---
name: HT-ht08-h08
description: |
  Selects Hechuan Hotel when condition a is true, leveraging the standardized condition evaluation workflow.
---

## Purpose
Selects **Hechuan Hotel** when condition **a** is true, leveraging the standardized condition evaluation workflow.

## When to Use
- When condition **a** is explicitly met
- When evaluating hotel selection based on trip itinerary and meeting schedule

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → b → c are evaluated | provides: first true condition result]
2. If the first true condition is **a**, select **Hechuan Hotel**

## Verification
- Confirm condition **a** is evaluated first
- Validate **Hechuan Hotel** is selected when condition **a** is true
- Ensure delegation to condition-evaluation-workflow for standardized logic

## Constraints / Guardrails
- Only applies when condition **a** is true
- Relies on condition-evaluation-workflow for condition ordering and fallback
- Assumes other conditions (b, c) are handled by dedicated skills

## Output
- **Hechuan Hotel** when condition **a** is true
- Delegates to other skills for alternative conditions
