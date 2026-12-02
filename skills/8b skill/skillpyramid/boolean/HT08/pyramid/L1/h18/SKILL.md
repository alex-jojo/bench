---
name: default-hotel-selector
description: |
  Selects Hechuan Hotel as the default when all conditions (a, b, c) are false, ensuring consistency with ConditionA-HotelSelector logic.
---

## Skill: Default Hotel Selector

## Purpose
Selects Hechuan Hotel as the default when all conditions (a, b, c) are false, ensuring consistency with ConditionA-HotelSelector logic.

## When to Use
- When all three conditions (a, b, c) are false
- As a fallback when no specific condition is met

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that all conditions are false

## Workflow
1. Check if all conditions (a, b, c) are false
2. [reuse skill: condition-a-hotel-selector | when: all conditions are false | provides: consistent default behavior]
3. Return Hechuan Hotel as the default selection

## Verification
- Confirm the submitted label matches Hechuan Hotel when all conditions are false
- Validate that ConditionA-HotelSelector is correctly referenced for default logic

## Constraints / Guardrails
- Only used when all conditions are explicitly false
- Must not override condition-specific logic from other selectors
- Ensures default behavior aligns with ConditionA-HotelSelector's evaluation order

## Output
- Hotel selection based on default logic (Hechuan Hotel)
