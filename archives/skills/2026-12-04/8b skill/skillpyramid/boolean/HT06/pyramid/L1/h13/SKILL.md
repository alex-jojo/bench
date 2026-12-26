---
name: HT-ht06-h13
description: |
  Selects hotel based on condition evaluation using shared logic
---

# Hotel Selection for Instance H13

## Purpose
Determines the correct hotel by reusing the shared condition evaluation logic with instance-specific parameters.

## When to Use
When evaluating hotel options for a business trip with specific condition facts (a, b, c, d, e, f) and hotel options.

## Inputs / Expected Context
- Condition facts: a, b, c, d, e, f derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Task-specific condition-to-hotel mappings

## Workflow
[reuse skill: condition-evaluation | when: "condition evaluation needed" | provides: "ordered condition checking"]  
The shared condition evaluation logic will determine the first true condition, and this skill will apply the task-specific hotel mapping based on the evaluation result.

## Verification
Confirm the selected hotel matches the first true condition's mapping as validated by the shared condition evaluation logic.

## Constraints / Guardrails
- Reuse the shared condition evaluation order (a → b → c → d → e → f) and first-true override rule
- Ensure task-specific condition-to-hotel mappings are correctly applied after evaluation
- Maintain the default hotel option for all false conditions

## Output
The hotel selected based on the first true condition from the shared evaluation sequence
