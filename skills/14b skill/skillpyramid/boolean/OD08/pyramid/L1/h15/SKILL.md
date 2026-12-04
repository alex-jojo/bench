---
name: OD-od08-h15
description: |
  **Skill Induction (Instance H15):** Evaluate promotion conditions with specific constraints on weekend orders and membership status.
---

# Skill Induction (Instance H15)

## Purpose
Determine the correct promotion when a first-time member places a weekend order, ensuring "Double points" is excluded based on observed feedback.

## When to Use
When analyzing promotion logic for first-time members (`a` and `b` true) who placed weekend orders (`f` true), and verifying that "Double points" does not apply.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions (specific to this case)
- Default promotion label ("No promotion" or other applicable rules)

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion logic | provides: promotion label based on conditions]
2. Confirm that the first condition (involving `a`, `b`, and `f`) does not trigger "Double points" as per feedback.
3. Verify that subsequent conditions (if any) or the default promotion align with the observed outcome.

## Verification
Ensure the promotion is not "Double points" when `a`, `b`, and `f` are true, and all six facts are used exactly once across the three conditions.

## Constraints / Guardrails
- Conditions must avoid triggering "Double points" for `a`, `b`, and `f` true.
- All six facts must be consumed uniquely across conditions.
- The order of conditions must align with the shared evaluation logic.

## Output
Confirmed promotion label (e.g., "Free shipping" or "No promotion") based on condition evaluation.
