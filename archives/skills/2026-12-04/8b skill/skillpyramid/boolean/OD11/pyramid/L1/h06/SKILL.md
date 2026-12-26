---
name: od-od11-h06
description: |
  Evaluates promotion based on condition prioritization using the shared schema, with specific feedback handling.
---

# Promotion Evaluation with Condition Prioritization

## Purpose
Determines the correct promotion label by evaluating ordered conditions against observed facts and feedback.

## When to Use
- Promotions depend on customer facts (e.g., membership, order channel, subtotal)
- Condition prioritization is critical for outcome determination
- Feedback validation is required to confirm correctness

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: (a AND b) > f > (d AND e)
- Promotion mapping: (a AND b) → "Double points", f → "Free shipping", (d AND e) → "CNY 20 off"
- Feedback: "CNY 20 off" is incorrect

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: facts and condition order | provides: promotion evaluation]
2. Validate against feedback to confirm correct label
3. Output final promotion label from ["Double points", "Free shipping", "No promotion"]

## Verification
- Confirm "CNY 20 off" is excluded due to feedback
- Ensure conditions are evaluated in (a AND b) > f > (d AND e) order
- Verify output is among "Double points", "Free shipping", or "No promotion"

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mapping must align with condition order
- Feedback validation is mandatory for correctness

## Output
Selected promotion label from: ["Double points", "Free shipping", "No promotion"]
