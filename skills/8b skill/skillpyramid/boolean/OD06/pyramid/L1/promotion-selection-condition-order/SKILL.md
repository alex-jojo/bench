---
name: promotion-selection-condition-order
description: |
  Selects the applicable promotion by sequentially evaluating three conditions using the six distinct facts (a, b, c, d, e, f) exactly once each, applying the first true condition's promotion label and defaulting to "No promotion" if none apply.
---

# Promotion Selection via Ordered Condition Evaluation

## Purpose
Determines the correct promotion by evaluating three conditions in sequence, each using a unique combination of the six facts (a, b, c, d, e, f), and applying the first true condition's label or the default "No promotion".

## When to Use
When resolving promotions based on ordered conditional checks involving the six facts (a, b, c, d, e, f) across three distinct conditions, with a fallback default.

## Inputs / Expected Context
- Three conditions, each using unique facts from a, b, c, d, e, f
- A default promotion label of "No promotion"
- A set of promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Evaluate the first condition (combination of facts).  
2. If true, apply its associated promotion label.  
3. If false, evaluate the second condition.  
4. If false, evaluate the third condition.  
5. If all three are false, apply the default label "No promotion".  

## Verification
Confirm:
- Each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions.
- Conditions are evaluated in the specified order.
- The first true condition determines the promotion.
- "No promotion" is only applied when all conditions are false.

## Constraints / Guardrails
- Conditions must use each fact exactly once across the three conditions.
- Conditions must be evaluated in the specified order.
- Cannot apply any promotion if any condition is true unless explicitly defined.
- The default "No promotion" is only used when all conditions are false.

## Output
The promotion label determined by the first true condition, or "No promotion" if all conditions are false.
