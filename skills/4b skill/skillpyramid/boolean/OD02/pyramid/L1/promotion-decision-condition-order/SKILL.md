---
name: promotion-decision-condition-order
description: |
  A high-level framework for determining promotions by sequentially evaluating three distinct conditions, each using unique facts, and applying the first true condition.
---

# Promotion Decision Based on Condition Evaluation Order  

## Purpose  
To abstract the procedural schema of evaluating three conditions in sequence to determine promotions, ensuring all six facts are used exactly once.  

## When to Use  
- When promotions depend on sequential condition checks.  
- When the first true condition among three determines the label.  
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions.  

## Inputs / Expected Context  
- Six facts:  
  - a: First order  
  - b: Member status  
  - c: App usage  
  - d: Subtotal ≥ CNY 200  
  - e: Store-brand item  
  - f: Order on Saturday/Sunday  

## Workflow  
1. **Evaluate Condition 1**: Check for a unique combination of facts (e.g., a and c). If true, apply the associated promotion.  
2. **Evaluate Condition 2**: Check for another unique combination (e.g., b and d). If true, apply the associated promotion.  
3. **Evaluate Condition 3**: Check for a third unique combination (e.g., e and f). If true, apply the associated promotion.  
4. **Default**: If none of the three conditions are true, apply "No promotion".  

## Verification  
- Confirm that each condition uses distinct facts (a, b, c, d, e, f) exactly once.  
- Validate that the first true condition in sequence is applied.  
- Ensure the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must collectively use all six facts exactly once.  
- No condition may overlap in fact usage.  
- The order of evaluation must be strictly sequential.  

## Output  
- "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first true condition.
