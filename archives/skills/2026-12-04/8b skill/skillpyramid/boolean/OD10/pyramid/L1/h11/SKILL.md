---
name: od-od10-h11
description: |
  Determine the correct promotion using sequential condition evaluation and feedback validation
---

# OD-od10-h11 Promotion Decision

## Purpose
Identify the correct promotion label by applying sequential condition evaluation and validating against feedback.

## When to Use
When resolving promotion selection with condition feedback and prioritized condition order.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions
- Feedback confirming or ruling out specific promotion labels

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are evaluated | provides: promotion]
2. Validate the selected promotion against feedback:
   - If "Double points" is ruled out, prioritize promotions tied to **d** (subtotal ≥200) or **e** (store-brand item)
   - Confirm the first true condition's promotion is applied
   - Validate the default is used when all conditions are false

## Verification
- Confirm the promotion aligns with feedback (e.g., "CNY 20 off" is correct when "Double points" is ruled out)
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Feedback must be validated against the selected promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default, validated against feedback
