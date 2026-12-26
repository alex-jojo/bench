---
name: HT-ht03-h01
description: |
  Maps **Songting Hotel** to the condition sequence where **e** (first visit) and **d** (late arrival) are the first true conditions after **a, b, c** are false.
---

# Hotel Selection for First Visit with Late Arrival  

## Purpose  
Define the hotel mapping for the scenario where **e** (first visit) and **d** (arrival after 22:00) are the first true conditions in the evaluation sequence **a → b → c → d → e → f**, with **a, b, c** being false.  

## When to Use  
When the condition-evaluation-for-hotel-selection skill identifies **e** and **d** as the first true conditions in the sequence **a → b → c → d → e → f**, and **a, b, c** are false.  

## Inputs / Expected Context  
- The condition-evaluation-for-hotel-selection skill has evaluated the condition sequence and determined **a = false**, **b = false**, **c = false**, **d = true**, **e = true**, and **f = false**.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluation sequence | provides: first true condition in a → b → c → d → e → f]  
2. If the first true condition is **d** (arrival after 22:00) and **e** (first visit), select **Songting Hotel**.  

## Verification  
- Confirm the condition-evaluation-for-hotel-selection skill correctly identified **d** and **e** as the first true conditions.  
- Verify **Songting Hotel** is selected as the output.  

## Constraints / Guardrails  
- This rule applies **only** when **d** and **e** are the first true conditions in the sequence.  
- **d** and **e** must both be true for this rule to trigger.  

## Output  
**Songting Hotel** selected based on **d** and **e** being the first true conditions in the evaluation sequence.
