---
name: HT-ht09-h10
description: |
  Determines the correct hotel based on condition evaluations, reusing shared logic for sequential condition checks.
---

# Hotel Selector for Condition a

## Purpose
Selects a hotel when condition **a** (meeting before 09:00 on check-in day) is true, using shared condition-checking logic.

## When to Use
When evaluating condition **a** to determine hotel selection, delegating condition-checking to a shared skill.

## Inputs / Expected Context
- Condition **a** (boolean flag)
- Hotel mapping for condition **a**
- Reuse of shared condition-checking logic

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: condition a is true | provides: sequential condition evaluation]
2. If condition **a** is true, select **Yunbo Hotel** (as **Songting Hotel** was invalidated for this condition).
3. If **a** is false, fall back to broader logic in the shared skill.

## Verification
Confirm hotel selection aligns with condition **a**'s mapping and shared evaluation order.

## Constraints / Guardrails
- Only applies to condition **a**; other conditions use shared logic.
- Must be paired with condition-specific hotel mappings for accuracy.

## Output
The hotel selected based on condition **a** or shared logic when **a** is false.
