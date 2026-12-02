---
name: od07-h12
description: |
  Applies **Double points** promotion when conditions a, b, and c are met in sequence.
---

# Double Points Promotion

## Purpose
Applies the "Double points" promotion when a customer is a first-time order (a), a member (b), and placed via the app (c).

## When to Use
When resolving promotions for orders meeting the criteria of first-time customer, membership, and app placement.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
[reuse skill: Condition-Evaluation-Order | when: a, b, c | provides: promotion label]
If the first true condition among a, b, or c is met, apply **Double points** promotion.

## Verification
- Confirm "Double points" is selected when a, b, and c are true.
- Validate that conditions are evaluated in order (a → b → c).

## Constraints / Guardrails
- Only applies to conditions a, b, and c.
- Does not handle promotions for other conditions (d, e, f).

## Output
Promotion label "Double points" when conditions a, b, and c are met in sequence.
