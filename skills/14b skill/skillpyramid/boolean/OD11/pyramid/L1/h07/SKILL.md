---
name: OD-od11-h07
description: |
  **Skill for Instance H07 using promotion-condition-evaluation**
---

# Promotion Application for Store-Brand Weekend Orders  

## Purpose  
Apply "Free shipping" promotion when an order includes a store-brand item (e = true) and was placed on a weekend (f = true), using shared promotion evaluation logic.  

## When to Use  
When processing an order with e = true and f = true, and no higher-priority conditions are met in the shared promotion evaluation sequence.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order).  
- Predefined condition order: e (Condition 1), c AND d (Condition 2), e AND f (Condition 3).  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]  
   - Pass the six facts (a, b, c, d, e, f) and the condition order (e → c AND d → e AND f) to the shared evaluation skill.  
2. If the shared evaluation returns "Free shipping", apply it.  
3. If no conditions match, apply the default promotion ("No promotion").  

## Verification  
Confirm the promotion matches the first true condition in the shared evaluation sequence, with e AND f being the third condition checked.  

## Constraints / Guardrails  
- The condition order (e → c AND d → e AND f) must be preserved in the shared evaluation.  
- This skill assumes "Free shipping" is the promotion associated with the e AND f condition.  
- Do not hardcode promotion labels; rely entirely on the shared evaluation output.  

## Output  
The first applicable promotion label (e.g., "Free shipping", "No promotion") based on the shared evaluation of conditions.
