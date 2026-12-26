---
name: condition-order-prioritization-schema
description: |
  A reusable pattern for evaluating promotions based on condition prioritization, default fallback, and condition-to-promotion mapping.
---

# Condition-Order-Prioritization Schema

## Purpose
Selects a promotion by evaluating conditions in a fixed order, applying the first true condition's mapped promotion, and using a default if none are met.

## When to Use
- Promotions depend on combinations of customer facts (e.g., membership, order channel, subtotal)
- Conditions must be explicitly ordered with priority
- Default fallback is required for unqualified cases

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f (or other fixed sequence)
- Promotion mapping: condition → label (e.g., a → "Double points", d → "CNY 20 off")

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: conditions are evaluated | provides: promotion selection]
2. Evaluate conditions in specified order
3. Apply first true condition's mapped promotion
4. If all conditions false, use default promotion
5. Validate against feedback to confirm correctness

## Verification
- Confirm first true condition's promotion matches observed label
- Ensure default applies when all conditions are false
- Check condition order consistency across instances

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mapping must be explicitly defined
- Default must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
