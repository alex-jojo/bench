---
name: evaluate-conditions-select-hotel
description: |
  Evaluate business trip conditions in order and select the first applicable hotel
---

# Evaluate Conditions and Select Hotel

## Purpose
Provide a reusable mechanism for evaluating hotel selection conditions in a predefined order and selecting the first applicable hotel based on the task structure.

## When to Use
When determining which hotel to book for a business trip based on a set of ordered conditions (a-f) with specific hotel mappings.

## Inputs / Expected Context
- A business trip itinerary with all six conditions (a-f) evaluated
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- A predefined order of condition evaluation

## Workflow
1. Evaluate conditions in the predefined order (a → b → c → d → e → f)
2. For each condition, check if it is true based on the trip details
3. When the first true condition is found:
   a. Select the hotel mapped to that condition
   b. Stop evaluating further conditions
4. If no conditions are true, select the default hotel

## Verification
- Confirm that conditions were evaluated in the correct order
- Verify that the first true condition was correctly identified
- Ensure the selected hotel matches the mapping for that condition

## Constraints / Guardrails
- Condition evaluation order must follow the task structure exactly
- Each condition must be evaluated as a standalone boolean (true/false)
- Hotel mappings must be defined separately in individual skills
- The default hotel is only used when all conditions are false

## Output
The hotel selected based on the first true condition in the evaluation sequence
