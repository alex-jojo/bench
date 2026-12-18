---
name: DefaultNoPromotion
description: |
  Applies the "No promotion" label when all three evaluation conditions are false, ensuring the default is selected when no qualifying criteria are met.
---

# DefaultNoPromotion

## Purpose
Determines the "No promotion" outcome when none of the three ordered conditions are satisfied, ensuring the default label is applied.

## When to Use
When evaluating an order and all three conditions (each combining the six facts a, b, c, d, e, f exactly once) are false, leading to the default promotion.

## Inputs / Expected Context
- Three conditions evaluated in order (each using unique facts from a, b, c, d, e, f)
- A default label of "No promotion"

## Workflow
1. Evaluate the first condition (combination of facts).  
2. If true, apply its promotion label.  
3. If false, evaluate the second condition.  
4. If false, evaluate the third condition.  
5. If all three are false, apply the default label "No promotion".

## Verification
Confirm all three conditions are explicitly false in the observation, and the default label is selected as the only valid outcome.

## Constraints / Guardrails
- Conditions must use each of the six facts exactly once across the three conditions.
- Conditions must be evaluated in the specified order.
- Cannot apply any promotion if any condition is true.

## Output
The promotion label "No promotion" when all three conditions are false.
