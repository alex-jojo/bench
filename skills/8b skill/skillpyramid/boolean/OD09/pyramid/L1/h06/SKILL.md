---
name: od-od09-h06
description: |
  Applies "Double points" promotion using shared condition evaluation for app and store-brand item conditions.
---

# Double Points Promotion Checker

## Purpose
Applies "Double points" promotion when order conditions (app placement and store-brand item) are met, using a shared condition evaluation workflow.

## When to Use
When checking if an order qualifies for "Double points" based on app placement (c) and store-brand item (e) conditions.

## Inputs / Expected Context
- Condition 1: App placement (c)
- Condition 2: Store-brand item (e)
- Condition 3: Membership status is "Member" (b)
- Default promotion ("No promotion") if conditions fail

## Workflow
[reuse skill: condition-order-evaluator | when: "Double points" conditions | provides: "Double points" promotion]
1. Evaluate the three conditions (c, e, b) in sequence using the condition-order-evaluator.
2. If any condition is met, apply the corresponding promotion (priority determined by condition order).
3. If no conditions are met, default to "No promotion".

## Verification
Confirm "Double points" is applied when either c or e is true (with priority to earlier conditions), and default behavior occurs otherwise.

## Constraints / Guardrails
- Relies on condition-order-evaluator for condition prioritization.
- Only applies to "Double points" promotion logic.
- Assumes external rules for condition-to-promotion mapping.

## Output
"Double points" promotion if any condition is met, otherwise "No promotion".
