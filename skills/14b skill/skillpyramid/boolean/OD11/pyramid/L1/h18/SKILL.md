---
name: OD-od11-h18
description: |
  Determine promotion for member app-order with store-brand item on weekend
---

# Promotion Evaluation for H18 Scenario

## Purpose
Delegate promotion determination to shared logic for member app-orders containing store-brand items on weekends, relying on fixed condition prioritization.

## When to Use
When evaluating promotions for orders meeting: member status (b), app-order (c), store-brand item (e), weekend placement (f), and subtotal ≥ CNY 200 (d).

## Inputs / Expected Context
- Boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)
- Predefined condition order and promotion mappings (delegated to shared skill)

## Workflow
1. [reuse skill: promotion-condition-evaluation | when: fact evaluation | provides: promotion determination]

## Verification
Confirm the shared skill returns "Double points" when e (store-brand item) is explicitly true in the input context.

## Constraints / Guardrails
- Must ensure e (store-brand item) is explicitly true in the input context
- Rely on shared skill's fixed condition order to handle prioritization
- Do not reimplement condition logic or verify evaluation details locally

## Output
Promotion label "Double points" confirmed via shared fact-based evaluation
