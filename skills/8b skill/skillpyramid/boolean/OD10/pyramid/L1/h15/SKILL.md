---
name: od-od10-h15
description: |
  Determine promotion based on ordered conditions using a shared evaluation process
---

# Promotion Evaluation for First Orders

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's reward, using a shared condition evaluation process.

## When to Use
For first-time orders (a) where promotion selection depends on sequential condition evaluation with a fallback default.

## Inputs / Expected Context
- Customer's first order status (a)
- Membership status (b)
- App-based order (c)
- Subtotal ≥ CNY 200 (d)
- Store-brand item (e)
- Weekend order (f)
- Three ordered conditions with promotion mappings
- Default promotion label

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: condition evaluation | provides: sequential promotion selection]
2. Prioritize conditions involving a (first order) and b (membership) as primary triggers
3. If any condition evaluates to true, apply its associated promotion
4. If all conditions fail, apply the default promotion "No promotion"

## Verification
- Confirm promotion selection follows the first true condition's mapping
- Validate default applies when all conditions are false
- Ensure condition evaluation order matches specified sequence

## Constraints / Guardrails
- Conditions must be explicitly ordered in the workflow
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations
- Cannot override shared evaluation logic

## Output
The promotion label determined by the first true condition or the default
