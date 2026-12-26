---
name: structured-promotion-evaluation-pattern
description: |
  **Abstract pattern for evaluating promotions using three ordered conditions and six binary facts (a-f).**
---

# Structured Promotion Evaluation Pattern  

## Purpose  
Define a high-level procedural framework for determining promotions by sequentially evaluating three conditions composed of six binary facts (a-f), where the first true condition dictates the outcome.  

## When to Use  
When designing or analyzing systems that apply mutually exclusive promotions based on ordered logical conditions involving customer status, order details, and contextual factors.  

## Inputs / Expected Context  
- Six binary facts:  
  a = First order  
  b = Membership status is "Member"  
  c = Order placed via app  
  d = Subtotal ≥ CNY 200  
  e = Order includes store-brand item  
  f = Order placed on weekend  

## Workflow  
1. **Condition Ordering**: Define three logical conditions using all six facts without overlap (e.g., `a AND b`, `d AND e`, `f AND c`).  
2. **Sequential Evaluation**: Apply conditions in order, stopping at the first true condition.  
3. **Promotion Mapping**: Assign mutually exclusive promotions (e.g., "Double points", "CNY 20 off", "Free shipping") to conditions.  
4. **Default Handling**: If all conditions are false, apply "No promotion".  

## Verification  
- Confirm that conditions use all six facts exactly once.  
- Validate that the first true condition (in order) matches the applied promotion.  
- Ensure promotions are mutually exclusive and evaluation order determines priority.  

## Constraints / Guardrails  
- Conditions must be logically disjoint (no overlapping facts).  
- Evaluation order must prioritize promotions explicitly (e.g., weekend orders override other rules).  
- Promotions must be mutually exclusive; only the first true condition applies.  

## Output  
A reusable framework for designing promotion logic that decomposes into lower-level skills (e.g., `OD-od10-h01`, `OD-od10-h03`, `OD-od10-h05`) implementing specific condition-promotion mappings.
