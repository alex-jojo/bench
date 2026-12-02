---
name: HT-ht08-h13
description: |
  Selects the appropriate hotel based on condition b (train arrival) with delegation to shared condition-a-hotel-selector for condition a prioritization
---

# Condition B Hotel Selector

## Purpose
Determines the correct hotel when condition `b` (train arrival) is true, prioritizing this condition over others in the evaluation sequence. Delegates condition `a` prioritization to the shared atomic skill.

## When to Use
- When condition `b` is true (lead guest's intercity leg is a train)
- When evaluating hotel selection in the order of conditions `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `b` is the first true condition in the evaluation order
- Access to shared condition-a-hotel-selector for condition `a` prioritization

## Workflow
1. Check if condition `b` is true (train arrival)
2. If true, select **Hechuan Hotel** as the primary choice
3. If condition `a` is true and evaluates before `b`, defer to [reuse skill: condition-a-hotel-selector | when: condition a true | provides: condition a prioritization]
4. If all conditions are false, use the default hotel via [reuse skill: condition-a-hotel-selector | when: all conditions false | provides: default hotel]

## Verification
- Confirm the submitted label matches Hechuan Hotel when `b` is true
- Validate that `b` is evaluated before other conditions in the sequence
- Ensure condition-a-hotel-selector handles condition `a` prioritization and default fallback

## Constraints / Guardrails
- Cannot override condition `b` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Delegates condition `a` logic to the shared atomic skill without reimplementing it

## Output
- Hotel selection based on the first true condition in the evaluation sequence, with delegation to shared condition-a-hotel-selector for condition `a` prioritization
