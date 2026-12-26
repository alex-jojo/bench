---
name: HT-ht06-h12
description: |
  Determines hotel selection when condition a (meeting before 09:00) is true
---

# Hotel Selection for Condition a

## Purpose
Selects the appropriate hotel when condition `a` is true, leveraging the shared condition-evaluation logic while enforcing task-specific exclusions.

## When to Use
When evaluating a business trip itinerary where condition `a` is true, and "Songting Hotel" must be excluded from consideration.

## Inputs / Expected Context
- Trip itinerary with condition facts (a, b, c, d, e, f)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: condition a is true | provides: first true condition hotel selection]
2. If condition `a` is true, explicitly exclude "Songting Hotel" from the selection based on task-specific rules.
3. Return the hotel selected by the condition-evaluation skill, ensuring "Songting Hotel" is not chosen for this condition.

## Verification
Confirm the selected hotel is not "Songting Hotel" and matches the first true condition's mapping in the task-specific rules.

## Constraints / Guardrails
- Only applicable when condition `a` is true.
- Must explicitly exclude "Songting Hotel" for this condition.
- Relies on the condition-evaluation skill to handle the core condition-checking logic.

## Output
The hotel selected based on condition `a`, excluding "Songting Hotel".
