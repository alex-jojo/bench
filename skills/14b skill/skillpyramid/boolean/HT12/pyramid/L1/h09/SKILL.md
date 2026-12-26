---
name: HT-ht12-h09
description: |
  **Instance-Specific Hotel Selection for H09:**
---

# Hotel Selection for Instance H09  

## Purpose
Delegate hotel selection to the shared condition-evaluation mechanism when conditions a (early meeting) and c (three-night stay) are met, mapping to Hechuan Hotel.  

## When to Use
When the lead guest's first meeting starts strictly before 09:00 on the day after check-in **and** the stay includes three consecutive nights.  

## Inputs / Expected Context
- A business trip itinerary with:
  - Meeting time after check-in (condition a)
  - Booking duration (condition c)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a and c are true | provides: hotel selection based on first applicable condition]
2. If conditions a and c are true, the shared evaluation process selects Hechuan Hotel.  

## Verification
- Confirm that the shared evaluation mechanism is triggered when a and c are true.
- Ensure Hechuan Hotel is selected only when a and c are true, with no local overrides.  

## Constraints / Guardrails
- Only applies when conditions a and c are explicitly true.
- Does not handle unresolved alternatives (e.g., d, e) directly—relies on shared logic.  

## Output
Hechuan Hotel, selected via the shared condition-evaluation process when conditions a and c are true.
