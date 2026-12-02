---
name: ht-ht08-h02
description: |
  Delegates hotel selection for condition `a` to standardized ConditionA-HotelSelector while maintaining Songting Hotel preference for condition `a` evaluations
---

# HT-ht08-h02: Condition A Hotel Selector Delegate

## Purpose
Delegates hotel selection for condition `a` (meeting before 09:00) to the standardized ConditionA-HotelSelector skill while maintaining original logic for Songting Hotel preference.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order
- Access to the ConditionA-HotelSelector skill

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. [reuse skill: condition-a-hotel-selector | when: `a` is true | provides: prioritized hotel selection for condition `a`]
3. Maintain Songting Hotel as the default selection for condition `a` when no overriding conditions apply

## Verification
- Confirm the submitted label matches the hotel selected by ConditionA-HotelSelector for condition `a`
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence, with Songting Hotel as the default for condition `a` when no overriding conditions apply
