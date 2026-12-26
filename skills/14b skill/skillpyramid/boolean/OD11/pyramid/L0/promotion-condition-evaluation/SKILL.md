---
name: promotion-condition-evaluation
description: |
  Evaluate fact combinations in fixed order to determine applicable promotion
---

# Promotion Condition Evaluation  

## Purpose  
Evaluate ordered conditions composed of fact combinations (e.g., `e`, `b AND c`, `d`) to determine the first applicable promotion, prioritizing conditions in a fixed sequence.  

## When to Use  
When selecting a promotion based on a customer's order facts (a, b, c, d, e, f), ensuring conditions are checked in the predefined order and only the first true condition is applied.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order).  
- Three predefined conditions with associated promotions.  
- A default promotion to apply if no conditions are met.  

## Workflow  
1. Check Condition 1: Evaluate its fact combination (e.g., `e`, `a AND b`, `b AND c`). If true, apply its associated promotion.  
2. If Condition 1 is false, check Condition 2: Evaluate its fact combination (e.g., `c AND d`, `d AND NOT f`, `e AND f`). If true, apply its promotion.  
3. If Condition 2 is false, check Condition 3: Evaluate its fact combination (e.g., `e OR f`, `b AND f`, `a AND d`). If true, apply its promotion.  
4. If all conditions are false, apply the default promotion.  

## Verification  
Confirm the promotion matches the first true condition in the fixed order, using the exact fact combinations defined for each condition.  

## Constraints / Guardrails  
- Conditions must use all six facts exactly once across the three conditions.  
- The order of conditions is critical (e.g., `e` may override `b AND c`).  
- No promotion logic (labels like "CNY 20 off") should be embedded in this skill; it only evaluates triggers.  

## Output  
The first applicable promotion label (e.g., "Double points", "CNY 20 off", "Free shipping", "No promotion") based on the evaluated conditions.

[reuse skill: promotion-condition-evaluation | when: evaluating fact combinations | provides: promotion evaluation logic]
