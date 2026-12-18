---
name: OD-od12-h14
description: |
  Determine promotion for orders meeting facts a (new customer), b (member), and e (store-brand item) using shared condition evaluation.
---

# Promotion Decision for New Customers

## Purpose
Determine the promotion for an order based on sequential condition checks, prioritizing new customers.

## When to Use
When evaluating promotions for orders that meet facts a (new customer), b (member), and e (store-brand item), with conditions ordered as a → b → e.

## Inputs / Expected Context
- Facts a (new customer), b (member), e (store-brand item) with boolean values.
- Predefined condition order: a → b → e.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: a → b → e | provides: first true condition result]
2. Map the first true condition to its promotion:
   - If condition a is true → "Double points"
   - If condition b is true → "CNY 20 off"
   - If condition e is true → "Free shipping"
   - Default → "No promotion" (invalid per feedback)

## Verification
Confirm the first true condition in the ordered list (a → b → e) is selected and mapped to "Double points" for new customers.

## Constraints / Guardrails
- Conditions must follow the strict order a → b → e.
- Only facts a, b, and e are evaluated in this specific case.
- "No promotion" is invalid for this instance per feedback.

## Output
"Double points" (confirmed as correct promotion for new customers)
