---
name: od-od02-h11
description: |
  Applies promotion based on condition evaluation order with feedback validation
---

# Promotion Decision with Feedback Validation

## Purpose
Applies promotion rules using condition evaluation order while validating against feedback constraints.

## When to Use
When determining promotions for orders with store-brand items and weekend placements, considering feedback that invalidates certain options.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement
- Feedback indicating incorrect promotion labels

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition check | provides: first true condition]
2. Map first true condition to promotion:
   - d → "CNY 20 off"
   - e → "Double points"
   - f → "Free shipping"
   - a → "Double points"
   - b → "Double points"
   - c → "Double points"
3. Validate against feedback: If "CNY 20 off" is ruled out, prioritize e/f for "Double points" or "Free shipping"
4. Default to "No promotion" if all conditions fail

## Verification
Confirm promotion mapping aligns with condition evaluation order. Validate feedback constraints eliminate invalid options.

## Constraints / Guardrails
- Strictly follows d > e > f > a > b > c evaluation order via delegated skill
- Cannot override feedback validation rules
- Requires all six facts for complete evaluation
- Preserves original promotion logic while delegating condition checks
- Must use the condition-evaluation-order skill for condition prioritization

## Output
Promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
