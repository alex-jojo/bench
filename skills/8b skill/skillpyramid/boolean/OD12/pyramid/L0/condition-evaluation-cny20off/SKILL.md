---
name: condition-evaluation-cny20off
description: |
  Evaluates conditions for "CNY 20 off" promotion by prioritizing membership (b), app placement (c), and subtotal (d) in sequence.
---

# Condition Evaluation for CNY 20 Off

## Purpose
Evaluate conditions in sequence to determine if the "CNY 20 off" promotion applies based on customer and order attributes.

## When to Use
When determining promotion eligibility for an order, check conditions in the priority order: membership (b) > app (c) > subtotal (d).

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
[reuse skill: condition-evaluation-cny20off | when: evaluating promotion eligibility | provides: condition priority check]
1. Retrieve promotion eligibility result from shared condition evaluation logic.
2. Return the promotion label based on the evaluation outcome.

## Verification
Confirm the promotion is applied when any of the first three conditions are true and evaluated before others. Validate that the promotion is not applied if all three are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: `b` > `c` > `d`.
- Store-brand items (`e`) and weekend orders (`f`) are not evaluated in this logic.
- This skill only handles "CNY 20 off" promotion logic; other promotions are managed separately.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
