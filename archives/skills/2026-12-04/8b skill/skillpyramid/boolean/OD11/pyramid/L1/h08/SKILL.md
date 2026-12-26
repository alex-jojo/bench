---
name: od-od11-h08
description: |
  Evaluates promotion for a first-time app user with subtotal ≥200, using condition prioritization and feedback validation.
---

# Promotion Evaluation for First-Order App Users

## Purpose
Determines the correct promotion for a first-time app user meeting subtotal thresholds, using condition prioritization and feedback validation.

## When to Use
- Customer placed first order (a is true)
- Order placed via app (c is true)
- Subtotal ≥ CNY 200 (d is true)
- Feedback confirms "Double points" is incorrect

## Inputs / Expected Context
- Observations: a (first order), c (app), d (subtotal ≥200)
- Condition order: a > c > d
- Promotion mapping: a → "Double points", c → "Free shipping", d → "CNY 20 off"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a, c, d | provides: promotion selection]
2. Validate against feedback to confirm correctness
3. If "Double points" is ruled out, resolve between "CNY 20 off" and "Free shipping" based on condition order

## Verification
- Confirm promotion is not "Double points" as per feedback
- Ensure "CNY 20 off" or "Free shipping" is selected based on condition priority
- Check that all six facts (a, b, c, d, e, f) are used exactly once across conditions

## Constraints / Guardrails
- Conditions must include all six facts exactly once
- Promotion mappings must align with condition priorities
- Default must be distinct from all condition mappings
- Feedback validation is required for correctness confirmation

## Output
Selected promotion label from: ["CNY 20 off", "Free shipping", "No promotion"]
