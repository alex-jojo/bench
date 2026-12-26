---
name: HT-ht10-h14
description: |
  **Provisional Skill for Instance H14**
---

Evaluate conditions a (meeting starts before 09:00 on day after check-in) and b (lead guest arrives by train) to determine hotel selection, delegating to shared condition evaluation logic.

# Provisional Skill for Instance H14

## Purpose
Determine the correct hotel selection when conditions a and b are true, leveraging shared condition evaluation logic to ensure consistent rule-based selection.

## When to Use
When processing a business trip itinerary where:
- Condition a is true (meeting starts before 09:00 on the day after check-in)
- Condition b is true (lead guest arrives by train)

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel
- Lower-level skill: [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f in sequence | provides: first applicable hotel selection]

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f in sequence | provides: first applicable hotel selection]
2. If conditions a and b are true, ensure Hechuan Hotel is excluded from selection
3. Return the hotel determined by the condition evaluation logic

## Verification
Confirm that:
- The condition-evaluation-logic is invoked in the correct sequence (a → b → c → d → e → f)
- Hechuan Hotel is excluded when conditions a and b are true
- The final hotel selection aligns with the first true condition in the evaluation sequence

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic for all condition checks
- Conditions must be evaluated in the exact order: a → b → c → d → e → f
- Hechuan Hotel is explicitly excluded when conditions a and b are true
- Default hotel is only used when all conditions are false

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence, with Hechuan Hotel excluded when conditions a and b are true.
