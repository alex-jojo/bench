---
name: Priority-Evaluation-By-Condition-Order
description: |
  Assign email priority based on hierarchical condition evaluation: check a+b+c → P0, then (d+e) or (d+f) → P1, then f → P2, defaulting to P3 if none apply.
---

# Priority Evaluation by Condition Order

## Purpose
Determine email priority using a strict sequence of condition checks that override each other in fixed order.

## When to Use
When evaluating email priority labels based on a predefined hierarchy of fact combinations.

## Inputs / Expected Context
Observations of six boolean facts: a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request).

## Workflow
1. Check if a ∧ b ∧ c → assign P0 immediately.
2. If not, check if (d ∧ e) ∨ (d ∧ f) → assign P1.
3. If not, check if f → assign P2.
4. If none apply, default to P3.

## Verification
Confirm priority matches the first true condition in the evaluation sequence, with earlier conditions overriding later ones.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (P0 → P1 → P2 → P3).
- No condition can be skipped or re-ordered during evaluation.
- The presence of a true condition in an earlier step prevents evaluation of subsequent steps.

## Output
Assigned priority label (P0, P1, P2, or P3) based on the first matching condition in the evaluation hierarchy.
