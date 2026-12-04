---
name: od-od09-h08
description: |
  Skill for Instance H08 using shared promotion evaluation
---

# Skill for Instance H08

## Purpose
Determine if "CNY 20 off" applies when a Member places an order via the App, using shared promotion evaluation logic.

## When to Use
When processing an order from a Member via the App, and the promotion hierarchy needs to be evaluated per the shared priority sequence.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: promotion evaluation hierarchy]
- The shared promotion evaluation logic will automatically check:
  1. a AND b → "Double points"
  2. d AND e → "Free shipping"
  3. f AND c → "CNY 20 off"
  4. Default to "No promotion" if none apply

## Verification
Confirm the reuse reference to evaluate-promotion-conditions correctly implements the priority sequence: a AND b > d AND e > f AND c > default.

## Constraints / Guardrails
- Must follow the shared promotion evaluation hierarchy
- Cannot override the priority sequence defined in the reused skill
- Assumes the shared skill correctly handles all edge cases

## Output
The applicable promotion determined by the shared evaluation logic, which may be "CNY 20 off" if conditions f AND c are met after higher-priority checks fail
