---
name: OD-od12-h14
description: |
  Determines promotion for instance H14 using shared condition evaluation logic
---

# Promotion Evaluation for Instance H14

## Purpose
Evaluate promotion eligibility using shared condition logic for "CNY 20 off" and other promotions.

## When to Use
When determining promotion for an order with facts a (first order) and e (store-brand item) true, and other facts false.

## Inputs / Expected Context
- Fact a (first order) is true
- Fact e (store-brand item) is true
- Facts b, c, d, and f are false

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d conditions | provides: CNY 20 off eligibility]
2. If "CNY 20 off" is eligible, apply it
3. Else, check if a (first order) is true → apply "Double points"
4. Else, check if e (store-brand item) is true → apply "CNY 20 off"

## Verification
Confirm promotion is "Double points" when a is true and shared logic returns no promotion. Validate "CNY 20 off" applies when e is true and shared logic is not triggered.

## Constraints / Guardrails
- Only evaluates conditions a and e when shared logic is not applicable
- Preserves original promotion logic for a and e
- Does not evaluate weekend orders (f) or store-brand items (e) in shared logic

## Output
Promotion label: "Double points" if a is true and shared logic fails, "CNY 20 off" if e is true and shared logic fails
