---
name: OD-od11-h01
description: |
  Skill for Future Cases with Reused Promotion Evaluation
---

# Skill for Future Cases

## Purpose
Apply promotion logic for orders with store-brand items, leveraging shared condition evaluation.

## When to Use
When evaluating promotions for orders that include store-brand items (e = true) and app placements (c = true), with specific fact combinations.

## Inputs / Expected Context
- Boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)

## Workflow
1. [reuse skill: promotion-condition-evaluation | when: fact evaluation | provides: promotion label]
   - Pass the six boolean facts (a, b, c, d, e, f) to the shared promotion-condition-evaluation skill.
   - The shared skill will evaluate conditions in fixed order: e (Condition 1), b AND c (Condition 2), d (Condition 3), then default.

## Verification
Confirm the promotion matches the first true condition in the fixed order: e (CNY 20 off) takes precedence over b AND c (Double points) and d (Free shipping), as evaluated by the shared promotion-condition-evaluation skill.

## Constraints / Guardrails
- Conditions must use all six facts exactly once across the three conditions.
- Evaluation order is critical (e overrides b AND c).
- No promotion logic is embedded in this skill; it relies on the shared evaluation.

## Output
The first applicable promotion label (e.g., "CNY 20 off", "Double points", "Free shipping", "No promotion") based on the shared condition evaluation.
