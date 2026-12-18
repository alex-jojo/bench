---
name: OD-od02-h04
description: |
  Applies the default "No promotion" when all condition facts (a–f) are false, delegating condition evaluation to the shared Condition-Evaluation-Logic skill.
---

# OD-od02-h04

## Purpose
Applies the default "No promotion" when all six facts (a–f) are false, as determined by the shared condition-evaluation logic.

## When to Use
When evaluating promotions and all six facts (a, b, c, d, e, f) are false, resulting in no applicable promotion.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- A condition-evaluation workflow from the shared skill.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: conditions are evaluated | provides: promotion label]
2. If the evaluation returns "No promotion" (all conditions false), apply the default label.
3. If any condition is true, the shared logic determines the promotion, and this skill does not override it.

## Verification
Confirm "No promotion" is selected when all facts are false. Validate that the shared logic correctly identifies this case.

## Constraints / Guardrails
- Only applies when all six facts are false.
- Does not override promotions determined by true conditions via the shared logic.

## Output
Promotion label: "No promotion" when all conditions (a–f) are false.
