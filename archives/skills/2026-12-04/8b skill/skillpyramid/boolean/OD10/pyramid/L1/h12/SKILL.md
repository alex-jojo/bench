---
name: od-od10-h12
description: |
  Determine promotion for first-time members using sequential condition evaluation
---

# Promotion Selection for First-Time Members

## Purpose
Identify the applicable promotion for customers who place their first order as members.

## When to Use
When evaluating promotions for first-time orders from members, prioritizing the "Double points" promotion.

## Inputs / Expected Context
- Customer is a first-time order (a)
- Customer is a member (b)
- Three ordered conditions: 
  1. a AND b
  2. c OR e
  3. d OR f
- Default promotion: "No promotion"

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: a AND b, c OR e, d OR f | provides: Double points, CNY 20 off, Free shipping, No promotion]
1. Evaluate conditions in sequence using the shared condition evaluation process
2. Apply "Double points" if a AND b is true
3. Use fallback promotions if earlier conditions fail
4. Default to "No promotion" if all conditions fail

## Verification
- Confirm "Double points" is applied when a AND b is true
- Validate fallback promotions for other condition combinations
- Ensure "No promotion" is used when all conditions fail

## Constraints / Guardrails
- Requires explicit condition ordering
- Conditions must map to unique promotions
- Default must be specified for all scenarios

## Output
Promotion label determined by the first true condition or the default
