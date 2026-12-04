---
name: od-od08-h13
description: |
  **Skill for Instance H13 with condition evaluation delegation**
---

# Evaluate Conditions for H13 Promotion Decision

## Purpose
Determine that no promotion applies when specific facts about the order and customer are present, using a reusable condition evaluation framework.

## When to Use
When the customer is a Member (b), placed the order via the App (c), includes a store-brand item (e), but has a merchandise subtotal < CNY 200 (d is false) and the order was not placed on Saturday/Sunday (f is false).

## Inputs / Expected Context
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions: 
  1. "d AND e" (subtotal ≥ 200 and store-brand item)
  2. "b AND c AND f" (member, app order, weekend)
  3. "a AND f" (first order and weekend)
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion label]
   a. Pass the three conditions ("d AND e", "b AND c AND f", "a AND f") and the default "No promotion" to the shared evaluation logic
   b. The shared logic will check conditions in order, apply the first true promotion, or default to "No promotion"

## Verification
Confirm that all six facts are used exactly once across the three conditions, and that the first true condition (or default) correctly results in "No promotion" based on the observed facts.

## Constraints / Guardrails
- Conditions must use unique fact combinations: "d AND e", "b AND c AND f", "a AND f"
- Order of conditions is critical: earlier conditions override later ones
- All six facts must be consumed exactly once across the three conditions

## Output
"No promotion" label applied based on condition evaluation
