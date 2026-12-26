---
name: ht-ht08-h14
description: |
  Delegates hotel selection for condition **a** to the canonical condition-a-hotel-selector skill
---

# HT-ht08-h14 Hotel Selector

## Purpose
Delegates hotel selection for condition **a** (meeting before 09:00) to the canonical condition-a-hotel-selector skill while preserving original constraints.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the ordered condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order
- Access to the canonical condition-a-hotel-selector skill

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. If true, trigger [reuse skill: condition-a-hotel-selector | when: a is true | provides: condition-specific hotel mapping]
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected by condition-a-hotel-selector
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence
