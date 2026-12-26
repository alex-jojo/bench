---
name: HT-ht03-h15
description: |
  **Skill for Instance H15 with Shared Evaluation Logic**
---

# Hotel Selection for Instance H15

## Purpose  
Select the correct hotel for instance H15 by delegating condition evaluation to a shared framework, using this instance's specific context.

## When to Use  
When processing a business trip itinerary for instance H15 with:  
- a = true (early meeting),  
- b = true (train travel),  
- e = true (first visit),  
- f = false (solo travel),  
- c = false (short stay),  
- d = false (early arrival).  

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- This instance's specific context: a = true, b = true, e = true, f = false, c = false, d = false.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]  
   - Pass the context: a = true, b = true, e = true, f = false, c = false, d = false.  

## Verification  
- Confirm the shared evaluation framework was invoked with the exact context for H15.  
- Verify the hotel selected corresponds to the first true condition (a, b, or e) in the ordered sequence.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order a → b → c → d → e → f.  
- The shared evaluation framework must be used with the explicitly provided context for H15.  

## Output  
The hotel selected based on the first true condition in the ordered evaluation sequence (a, b, or e) for instance H15.
