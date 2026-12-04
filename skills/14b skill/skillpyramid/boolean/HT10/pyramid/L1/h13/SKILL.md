---
name: HT-ht10-h13
description: |
  **Condition-based hotel selection for H13 using evaluation framework**
---

# Condition-based Hotel Selection for H13

## Purpose
Select the appropriate contract hotel for a business trip itinerary by evaluating six conditions (a-f) in sequence using a shared evaluation framework.

## When to Use
When processing a trip itinerary where:
- e (first visit) is true
- d (arrival ≥ 22:00 on check-in date) is true
- Other conditions (a, b, c, f) are explicitly false

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, group size)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f | provides: ordered condition check and hotel selection]
2. Input trip details to the condition-evaluation-logic
3. The framework evaluates conditions in strict order: a → b → c → d → e → f
4. The first true condition determines the selected hotel
5. If all conditions are false, use the default hotel

## Verification
Confirm the selected hotel matches the first true condition in the evaluation sequence (d in this case) or the default when all are false. Validate against lower-level condition-to-hotel mappings.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order: a → b → c → d → e → f
- Default hotel is only used when all conditions are explicitly false
- Lower-level condition skills define specific hotel mappings

## Output
A selected hotel from {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence or the default when all conditions are false.
