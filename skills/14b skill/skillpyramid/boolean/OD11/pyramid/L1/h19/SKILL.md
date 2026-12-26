---
name: OD-od11-h19
description: |
  Determine promotion label for order H19 using fact evaluation
---

# Order H19 Promotion Evaluation

## Purpose  
Delegate promotion label determination to the shared promotion-condition-evaluation skill, ensuring correct application of fixed condition order and fact combinations.

## When to Use  
When processing order H19 with known facts: a (true), b (true), c (true), d (false), e (false), f (false).

## Inputs / Expected Context  
- Boolean facts: a (first order: true), b (member: true), c (app: true), d (subtotal ≥ 200: false), e (store-brand item: false), f (weekend order: false).

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]
2. Confirm the evaluation result matches the expected output of "No promotion" by validating:
   - Condition 1 (e: false) fails
   - Condition 2 (b AND c: true but d is false) fails
   - Condition 3 (e OR f: false) fails
   - Default "No promotion" applies

## Verification  
Validate the returned label is "No promotion" and matches the shared evaluation logic's condition order and fact combinations.

## Constraints / Guardrails  
- Must use only the shared promotion-condition-evaluation skill for logic  
- Cannot implement or hardcode any promotion rules locally  
- Must verify the shared skill's condition order produces the expected result  

## Output  
The correct promotion label for order H19, which is "No promotion" based on the shared evaluation logic.
