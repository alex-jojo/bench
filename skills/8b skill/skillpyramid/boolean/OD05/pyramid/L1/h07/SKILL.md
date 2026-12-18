---
name: od-od05-h07
description: |
  Evaluates promotion eligibility with condition priority and additional context checks
---

# Promotion Eligibility Evaluator

## Purpose
Determine promotion eligibility by evaluating condition combinations and priority rules with additional context checks.

## When to Use
When assessing promotions that depend on specific condition combinations, priority order, and context-specific factors like app orders or store-brand items.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `c` (boolean): Order placed through the app
- `e` (boolean): Order includes store-brand item

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a, d, f | provides: condition priority]
2. If "Double points" is selected from step 1 → Apply "Double points"
3. Else if "CNY 20 off" is selected from step 1 and `c` is true → Apply "CNY 20 off"
4. Else if "Free shipping" is selected from step 1 and `e` is true → Apply "Free shipping"
5. Else → Default to "No promotion"

## Verification
Confirm promotion matches the first true condition in priority order and required combinations.

## Constraints / Guardrails
- Prioritizes conditions in strict order: a → d → f
- Combinations require additional facts (c, e) to activate promotions
- Default applies when all conditions fail or combinations are unmet

## Output
The promotion label based on condition priority and combinations: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
