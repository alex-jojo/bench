---
name: HT-ht10-h06
description: |
  **Instance-Specific Hotel Selection for H06**
---

# Instance-Specific Hotel Selection for H06

## Purpose
Select the appropriate contract hotel for business trip itineraries by evaluating predefined conditions (a-f) in sequence, leveraging shared evaluation logic.

## When to Use
When processing a business trip itinerary where:
- A meeting starts before 09:00 (condition a)
- The lead guest arrives via train (condition b)
- The lead guest is not visiting the destination for the first time (condition e)

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, group size)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f | provides: hotel selection based on first true condition]
2. The condition-evaluation-logic will:
   - Check condition a (meeting before 09:00) first
   - If false, check condition b (train arrival) and condition e (not first visit) in sequence
   - If condition b AND NOT e is true, select the mapped hotel
   - If all conditions are false, use the default hotel

## Verification
Confirm that the selected hotel matches the first true condition in the evaluation sequence (a → b → e) or the default hotel when all conditions are false. Validate against the condition-evaluation-logic's implementation.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order: a → b → c → d → e → f
- The default hotel is only used when all conditions are explicitly false
- Specific condition-to-hotel mappings are defined in the condition-evaluation-logic

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence or the default when all conditions are false.
