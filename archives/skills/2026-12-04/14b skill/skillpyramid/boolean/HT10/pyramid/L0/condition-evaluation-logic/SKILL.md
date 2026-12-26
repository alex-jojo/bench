---
name: condition-evaluation-logic
description: |
  Structured logic for evaluating six conditions (a-f) in sequence to determine the first applicable hotel selection.
---

# Condition Evaluation Logic

## Purpose
Provide a reusable atomic capability to evaluate six conditions (a-f) in strict order, selecting the first applicable hotel based on condition-to-hotel mappings defined in lower-level skills.

## When to Use
When processing business trip itineraries to determine the appropriate contract hotel, following a predefined sequence of condition checks to ensure consistent and rule-based selection.

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, group size)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel
- Lower-level skills defining condition-to-hotel mappings for each of a-f

## Workflow
1. Evaluate conditions in strict order: a → b → c → d → e → f
2. For each condition:
   - Check if the condition is true based on trip data using the corresponding lower-level skill
   - If true, select the hotel mapped to that condition (via reuse reference to the specific condition skill)
3. If no conditions are true, use the default hotel
4. Conditions are evaluated sequentially; earlier conditions override later ones

## Verification
Confirm that the selected hotel aligns with the first true condition in the evaluation sequence, or the default if all conditions are false. Validate against lower-level skill mappings for condition-to-hotel assignments.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order: a → b → c → d → e → f
- No condition can override a previously evaluated condition
- Default hotel is only used when all conditions are explicitly false
- Each condition-to-hotel mapping is implemented by a separate lower-level skill
- Lower-level skills must be consulted for specific condition-to-hotel logic

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence or the default when all conditions are false.
