---
name: HT-ht09-h07
description: |
  Determines hotel selection based on the first true condition (a-f) using a shared evaluation logic.
---

# HT-ht09-h07: Hotel Selection via Condition Evaluation

## Purpose
Delegates hotel selection to a shared condition-evaluation skill, ensuring consistent logic across scenarios.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true)
- When prioritizing the first true condition (a-f) for hotel selection
- When the hotel choice depends on sequential condition checks

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to evaluate-first-true-condition-for-hotel

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition evaluation]
2. Use the evaluated condition to determine the hotel:
   - If condition a is true → Yunbo Hotel
   - If condition b is true → Songting Hotel
   - If condition c is true → Hechuan Hotel
   - If condition d is true → Qinglan Hotel
   - If condition e is true → Qinglan Hotel
   - Default → Qinglan Hotel

## Verification
- Confirm the first true condition is correctly identified
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
Hotel selection based on the first true condition (a-f) or default
