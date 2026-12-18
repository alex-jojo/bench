---
name: od-od11-h10
description: |
  Applies promotion based on condition evaluation results from a shared logic module
---

# Promotion Decision Logic

## Purpose
Applies promotion based on customer order characteristics using a standardized condition evaluation framework.

## When to Use
When determining promotions for orders with specific conditions related to membership, order placement method, subtotal, store-brand items, and day of week.

## Inputs / Expected Context
- Order details including membership status, placement method, subtotal, store-brand items, and order day
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion label]
2. Return the promotion label determined by the condition evaluation

## Verification
Confirm promotion selection matches the first true condition in the evaluation sequence. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Must use all six facts (a-f) exactly once in condition evaluation
- Evaluation order is strictly sequential
- Default "No promotion" only applies when all conditions are false
- Promotion-specific logic must be handled through the shared evaluation framework

## Output
The promotion label based on the first true condition or "No promotion" as default
