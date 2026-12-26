---
name: promotion-evaluation-logic
description: |
  Evaluate promotions using ordered conditions composed of six binary facts with a default fallback
---

# Promotion Evaluation Based on Ordered Conditions with Six Binary Facts

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## When to Use
When assessing customer orders for applicable promotions based on a predefined set of six binary facts (a-f) and their logical combinations.

## Inputs / Expected Context
- Six binary facts: 
  a = First order (zero prior completed orders)
  b = Membership status is "Member"
  c = Order placed through the app
  d = Merchandise subtotal ≥ CNY 200
  e = Order includes store-brand item
  f = Order placed on Saturday or Sunday
- Default promotion label "No promotion"

## Workflow
1. Evaluate conditions in predefined order, each being a logical expression of 1-3 facts
2. For each condition:
   a. Check if the logical expression evaluates to true
   b. If true, apply the corresponding promotion label
   c. Stop evaluation after the first true condition
3. If all conditions evaluate to false, apply the default "No promotion"

## Verification
Confirm that the applied promotion matches the first true condition in the evaluation sequence, or the default if no conditions apply.

## Constraints / Guardrails
- Each of the six facts (a-f) must be used exactly once across all conditions
- Condition order determines priority (earlier conditions override later ones)
- Promotion labels must be one of: "Double points", "CNY 20 off", "Free shipping", "No promotion"
- No condition may reuse the same fact more than once

## Output
The applicable promotion label determined by the first true condition in the evaluation sequence, or the default "No promotion" if no conditions apply.
