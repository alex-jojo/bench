---
name: od-od02-h03
description: |
  Applies promotion based on condition-evaluation-order results
---

# Promotion Application

## Purpose
Applies promotions using the condition-evaluation-order skill to determine eligibility.

## When to Use
When determining promotions based on order characteristics and system rules.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions checked | provides: first true condition]
2. Based on the first true condition from condition-evaluation-order:
   - If d: Apply "CNY 20 off"
   - If e: Apply "Free shipping"
   - If f: Apply "Double points"
   - If a: Apply "No promotion"
   - If b: Apply "No promotion"
   - If c: Apply "No promotion"
   - If none: Apply "No promotion" default

## Verification
Confirm promotion matches the first true condition from condition-evaluation-order. Validate that no condition is checked more than once.

## Constraints / Guardrails
- Must strictly follow condition-evaluation-order results
- Cannot modify condition prioritization
- Requires all six facts to be available for complete evaluation
- Does not include condition checking - only promotion logic

## Output
Promotion label based on condition evaluation sequence
