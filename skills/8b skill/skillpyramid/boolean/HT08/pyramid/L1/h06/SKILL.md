---
name: HT-ht08-h06
description: |
  Selects hotel based on condition priorities, reusing condition-a-hotel-selector for `a`-specific mappings
---

# HT-ht08-h06 Hotel Selector

## Purpose
Determines the correct hotel by evaluating conditions `a → b → c` in sequence, reusing the condition-a-hotel-selector for `a`-specific mappings while maintaining task-specific constraints.

## When to Use
- When evaluating hotel selection with prioritized conditions `a → b → c`
- When condition `a` (meeting before 09:00) is true and requires delegation to the condition-a-hotel-selector

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order
- Access to the condition-a-hotel-selector skill for `a`-specific mappings

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. If true, [reuse skill: condition-a-hotel-selector | when: `a` is true | provides: `a`-specific hotel mapping]
3. If `a` is false, check condition `b` (train arrival) and condition `c` (three consecutive nights)
4. If `c` is true and `e` (first visit) is false, select **Songting Hotel**
5. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition
- Validate that `a` is evaluated before other conditions in the sequence
- Ensure the condition-a-hotel-selector is correctly referenced when `a` is true

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Reuse of condition-a-hotel-selector is required when `a` is true
- Task-specific constraints (e.g., train arrival exclusions) remain local to this skill

## Output
- Hotel selection based on the first true condition in the evaluation sequence
