---
name: od-od10-h19
description: |
  Handle promotion selection for instance h19 with first-order condition using shared evaluation
---

# Handle Promotion Selection for Instance H19

## Purpose
Determine promotion for an order where the customer's first order (a) is true, and other conditions are false. Delegates condition evaluation to a shared reusable process.

## When to Use
When processing an order where fact a (first order) is true, and other conditions (b-f) are false. Specifically handles the scenario where "Free shipping" was incorrectly submitted.

## Inputs / Expected Context
- Fact a (first order) is true
- Facts b, c, d, e, f are false
- Promotion conditions: a → "Double points", e → "CNY 20 off", f → "Free shipping"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions ordered a→e→f | provides: first true condition promotion]
2. Confirm "Double points" is applied due to fact a being true
3. Validate "Free shipping" is ruled out per feedback
4. Maintain default "No promotion" for unobserved condition combinations

## Verification
- Confirm "Double points" is selected when a is true
- Validate feedback correctly rules out "Free shipping"
- Ensure default remains available for other scenarios

## Constraints / Guardrails
- Only applicable when a is true and other conditions are false
- Preserves instance-specific promotion mappings (a→Double points)
- Maintains uncertainty about unobserved condition relationships

## Output
Promotion label "Double points" for first orders, with "Free shipping" and "CNY 20 off" excluded per feedback
