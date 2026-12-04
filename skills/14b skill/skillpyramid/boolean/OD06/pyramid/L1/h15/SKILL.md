---
name: OD-od06-h15
description: |
  Confirm "CNY 20 off" is invalid when d, e, and f are true by delegating to shared condition evaluation framework
---

# OD-od06-h15

## Purpose  
Verify that "CNY 20 off" is not the correct promotion for orders with d (subtotal ≥ 200), e (store-brand item), and f (weekend) by leveraging the shared condition evaluation framework

## When to Use  
- When verifying promotion eligibility for orders with d, e, and f all true  
- When resolving conflicts where multiple conditions could apply  

## Inputs / Expected Context  
- Boolean flags for facts d (d), e (e), and f (f)  
- Reuse reference to `evaluate-ordered-conditions-with-priority-hierarchy`  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion eligibility | provides: first applicable promotion label]  
2. Confirm the shared framework evaluates conditions in priority order, applying the first true condition  
3. Verify that when d, e, and f are all true, the framework applies a higher-priority condition (e.g., d AND e OR d AND f) before "CNY 20 off"  

## Verification  
Confirm the shared framework returns a promotion other than "CNY 20 off" when d, e, and f are explicitly true  

## Constraints / Guardrails  
- Assumes conditions are defined with proper priority order in the shared framework  
- Requires d, e, and f to be explicitly true in input context  
- Does not override the shared framework's condition definitions  

## Output  
Confirmation that "CNY 20 off" is not the correct promotion for orders with d, e, and f true based on shared framework evaluation
