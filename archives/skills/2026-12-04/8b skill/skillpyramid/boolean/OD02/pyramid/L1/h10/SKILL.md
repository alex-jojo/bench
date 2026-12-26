---
name: od-od02-h10
description: |
  Applies promotions by reusing condition evaluation order to determine eligible promotions
---

# Promotion Application

## Purpose
Applies promotions by reusing the condition-evaluation-order skill to determine eligible promotions based on order characteristics.

## When to Use
When a promotion needs to be applied based on customer order attributes and condition priority rules.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
2. Use the first true condition from the evaluation to select the applicable promotion
3. If no conditions are met, apply "No promotion" default

## Verification
Confirm promotion is applied based on the first true condition from the condition-evaluation-order skill. Validate that the condition order (d > e > f > a > b > c) is enforced through the referenced skill.

## Constraints / Guardrails
- Relies on condition-evaluation-order to enforce strict condition priority
- Cannot modify condition prioritization
- Requires all six facts to be available for complete evaluation
- Does not include promotion logic - only condition checking

## Output
Promotion label based on first true condition from condition-evaluation-order skill
