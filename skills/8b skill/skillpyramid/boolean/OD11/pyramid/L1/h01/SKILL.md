---
name: od-od11-h01
description: |
  Applies promotion logic for customers who are members (b), placed via app (c), and include store-brand items (e), using sequential condition evaluation
---

# Promotion Decision for Member App Users with Store-Brand Items

## Purpose
Applies promotion logic for customers who are members (b), placed via app (c), and include store-brand items (e), using the shared condition evaluation framework.

## When to Use
When a customer meets facts b, c, and e but none of the three conditions (which collectively use all six facts a-f) are satisfied.

## Inputs / Expected Context
- Customer membership status (b)
- Order placement method (c)
- Store-brand item inclusion (e)
- All six facts (a-f) used exactly once across three conditions
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f | provides: sequential evaluation]
2. Pass all six facts (a-f) as inputs to the shared evaluation logic
3. The evaluation framework checks conditions in sequence and defaults to "No promotion" when all are false

## Verification
Confirm the evaluation logic correctly identifies all conditions as false and defaults to "No promotion".

## Constraints / Guardrails
- Must use all six facts exactly once across three conditions
- Evaluation order is strictly sequential
- Promotion-specific logic is handled by the shared framework
- Default only applies when all conditions are false

## Output
"No promotion" when all conditions are false, as confirmed by the shared evaluation logic
