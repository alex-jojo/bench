---
name: od-od05-h11
description: |
  Confirms "Double points" applies when app usage (c) or weekend order (f) is true, using condition priority evaluation.
---

# Double Points Confirmation

## Purpose
Confirm "Double points" promotion applies when app usage (c) or weekend order (f) is true, using condition priority evaluation.

## When to Use
When verifying "Double points" applies to orders placed via app or on weekends, using the condition priority evaluator.

## Inputs / Expected Context
- `c` (boolean): Order placed through the app
- `f` (boolean): Order placed on Saturday/Sunday
- `a` (boolean): First order
- `d` (boolean): Subtotal ≥ CNY 200

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a, d, f | provides: promotion decision]
2. If the evaluator returns "Double points" (via condition `a`), confirm promotion applies
3. If evaluator returns "CNY 20 off" (via condition `d`), rule out "Double points"
4. If evaluator returns "Free shipping" (via condition `f`), rule out "Double points"
5. If evaluator defaults to "No promotion", confirm no applicable promotion

## Verification
Check if "Double points" is the first true condition in the evaluation sequence (specifically `a`).

## Constraints / Guardrails
- Relies on condition-priority-evaluator for accurate promotion determination
- Assumes conditions a, d, f are evaluated in priority order
- Does not handle condition combinations beyond a, d, f

## Output
Confirms "Double points" applies to orders with app usage (c) or weekend orders (f), using condition priority evaluation.
