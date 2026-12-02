---
name: od-od02-h01
description: |
  Applies promotions based on condition-evaluation-order results
---

# Promotion Decision

## Purpose
Applies promotions based on condition-evaluation-order results, mapping first true conditions to specific promotions.

## When to Use
When determining promotions for orders with available condition facts (a-f).

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions available | provides: condition priority result]
2. Map first true condition to promotion:
   - d → "CNY 20 off"
   - e → "Free shipping"
   - f → "Free shipping"
   - a → "Double points"
   - b → "Double points"
   - c → "No promotion"
3. If no conditions met, apply "No promotion" default

## Verification
Confirm condition-evaluation-order is invoked with all six facts. Validate promotion mapping matches condition priority.

## Constraints / Guardrails
- Must use exact condition-evaluation-order priority (d > e > f > a > b > c)
- Cannot modify condition prioritization
- Requires all six facts for complete evaluation
- Promotion mapping is fixed per condition

## Output
Promotion label: "CNY 20 off", "Free shipping", "Double points", or "No promotion"
