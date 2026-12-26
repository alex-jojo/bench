---
name: od-od11-h10
description: |
  Determine "No promotion" outcome for specific order facts using shared evaluation logic
---

# Order Promotion Evaluation (H10 Case)

## Purpose  
Apply "No promotion" when all promotion conditions fail, leveraging shared fact-combination evaluation logic.

## When to Use  
When processing an order with these facts:  
- First order (a)  
- Non-member status (¬b)  
- Website placement (¬c)  
- Subtotal ≥ CNY 200 (d)  
- Includes store-brand item (e)  
- Placed on Saturday (f)  

## Inputs / Expected Context  
- Boolean facts: a, b (false), c (false), d, e, f  
- Predefined condition order from `promotion-condition-evaluation`  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]  
2. Confirm the shared evaluation returns "No promotion" when:  
   - Condition 1 (e.g., `e AND c`) fails (c is false)  
   - Condition 2 (e.g., `c AND d`) fails (c is false)  
   - Condition 3 (e.g., `a`) fails (a is true but overridden by earlier conditions)  

## Verification  
Validate that "No promotion" is selected when all three conditions fail, even with true facts (d, e, f). Ensure the shared skill's evaluation order correctly prioritizes conditions.  

## Constraints / Guardrails  
- Does not implement promotion logic directly; relies on shared evaluation  
- Assumes condition order includes `e AND c` as Condition 1  
- Requires `promotion-condition-evaluation` to handle fact combination prioritization  

## Output  
"No promotion" label when all promotion conditions fail according to shared evaluation logic
