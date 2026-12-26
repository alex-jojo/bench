---
name: Hierarchical-Email-Priority-Evaluation
description: |
  Evaluate email priority through a strict sequence of condition checks that override each other in fixed order.
---

# Hierarchical Email Priority Evaluation

## Purpose
Determine email priority labels (P0-P3) by evaluating conditions in a predefined hierarchy, where earlier conditions override later ones.

## When to Use
When assessing email urgency based on a structured evaluation of six boolean facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f).

## Inputs / Expected Context
Observations of the six boolean facts (a-f) present in the email.

## Workflow
1. **Check for P0**: If a (service failure), b (business impact), and c (no workaround) are all true, assign **P0** immediately.
2. **Check for P1**: If none of the above, evaluate whether (d ∧ e) or (d ∧ f) is true. If so, assign **P1**.
3. **Check for P2**: If none of the above, check if f (urgent request) is true. If so, assign **P2**.
4. **Default to P3**: If none of the conditions apply, assign **P3**.

## Verification
Confirm that the priority label matches the first true condition in the evaluation sequence, with earlier conditions taking precedence over later ones.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (P0 → P1 → P2 → P3).
- No condition can be skipped or reordered during evaluation.
- The presence of a true condition in an earlier step prevents evaluation of subsequent steps.

## Output
Assigned priority label (P0, P1, P2, or P3) based on the first matching condition in the evaluation hierarchy.
