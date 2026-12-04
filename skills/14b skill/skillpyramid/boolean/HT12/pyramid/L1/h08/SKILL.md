---
name: ht-ht12-h08
description: |
  Hotel selection for trajectory H08 using shared evaluation logic
---

# Hotel Selection for Trajectory H08

## Purpose
Determine the correct contract hotel for this specific trip using predefined condition-to-hotel mappings with the shared evaluation framework.

## When to Use
When processing the business trip itinerary for trajectory H08, after evaluating conditions a-f and their truth values.

## Inputs / Expected Context
- Condition a: true (meeting before 09:00)
- Condition d: true (arrival after 22:00)
- Condition e: true (first visit to destination)
- Condition c: true (3+ consecutive nights)
- Condition b: false (flight + metro)
- Condition f: false (only lead guest)
- Predefined condition-to-hotel mappings:
  - a → Songting Hotel
  - d → Yunbo Hotel
  - e → Qinglan Hotel
  - Default → Hechuan Hotel

## Workflow
[reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: hotel label based on condition priority]
  - Pass conditions a-f with their truth values
  - Include the specific condition-to-hotel mappings for this trajectory
  - Set default hotel as Hechuan Hotel

## Verification
Confirm that the shared evaluation logic (standardized-condition-evaluation) correctly prioritizes condition a (Songting Hotel) over d (Yunbo Hotel) and e (Qinglan Hotel), and only defaults to Hechuan Hotel when all conditions are false.

## Constraints / Guardrails
- This skill only defines the specific condition-to-hotel mappings for trajectory H08
- The actual evaluation order and logic are delegated to the shared skill
- The default hotel (Hechuan) is only used when all conditions are explicitly false

## Output
The hotel label determined by the shared evaluation logic, which for this trajectory should map condition a to Songting Hotel.
