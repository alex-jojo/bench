---
name: od-od01-h10
description: |
  Determines "Double points" promotion for first-time members (a and b) with fallback to CNY 20 off condition check.
---

# Double Points Promotion Check

## Purpose
Applies "Double points" when customer has no prior orders (a) and is a member (b). Fallback to CNY 20 off condition check if primary conditions fail.

## When to Use
- For customers with no prior orders (a) and membership (b)
- When needing to evaluate CNY 20 off eligibility as secondary fallback

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (member), `c` (app), `d` (subtotal ≥ CNY 200), `e` (store-brand), `f` (weekend)
- Reuse of CNY 20 off condition check for secondary evaluation

## Workflow
1. Check if `a` (first order) and `b` (member) are true. If yes, apply "Double points".
2. If primary conditions fail, reuse [reuse skill: cny-20-off-promotion-condition-check | when: primary conditions fail | provides: sequential condition evaluation]
3. If no conditions apply, default to "No promotion".

## Verification
- Confirm "Double points" is applied when `a` and `b` are true
- Ensure fallback to CNY 20 off condition check when primary conditions fail
- Validate "No promotion" when all conditions are false

## Constraints / Guardrails
- Prioritizes `a` and `b` as primary conditions
- Relies on CNY 20 off condition check for secondary evaluation
- Does not handle combinations with other conditions (covered in other skills)

## Output
- "Double points" if `a` and `b` are true
- Fallback to "CNY 20 off" or "No promotion" based on secondary conditions
