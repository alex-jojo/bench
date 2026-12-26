---
name: od-od11-h15
description: |
  Evaluates promotion eligibility using the condition-order-prioritization-schema with specific condition combinations and feedback validation.
---

# Promotion Evaluation for OD-od11-h15

## Purpose
Determines promotion eligibility by evaluating condition combinations against customer observations using the condition-order-prioritization-schema.

## When to Use
- Assessing promotions for orders with specific fact combinations (e.g., app orders, weekend purchases)
- Validating "No promotion" fallback when key conditions (e.g., store-brand items, membership) are unmet

## Inputs / Expected Context
- Observations: a (first order), c (app), d (subtotal ≥200), f (weekend)
- Condition order: (d AND f) > (a AND c) > (b AND e)
- Promotion mapping: (d AND f) → "Free shipping", (a AND c) → "Double points", (b AND e) → "CNY 20 off"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: "promotion evaluation" | provides: "condition-to-promotion mapping"]
2. Validate conditions against observed facts and apply mapped promotion
3. Confirm promotion matches observed label

## Verification
- Confirm promotion matches observed label
- Ensure conditions are evaluated in specified order
- Verify "No promotion" applies when all condition combinations fail

## Constraints / Guardrails
- Conditions must use facts a, c, d, f, b, e exactly once
- Promotion mapping must explicitly define condition-to-label relationships
- Default "No promotion" must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
