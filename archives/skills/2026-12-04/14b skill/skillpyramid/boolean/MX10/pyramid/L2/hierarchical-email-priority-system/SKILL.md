---
name: Hierarchical-Email-Priority-System
description: |
  A structured framework for evaluating email urgency based on ordered conditions (a+b+c > d+e+f > default P3) with explicit priority mappings and exception handling.
---

# Hierarchical Email Priority System  

## Purpose  
Provide a unified schema for determining email priority (P0-P3) by evaluating three ordered conditions: service failure + business impact + workaround availability, then deadline + executive sender + urgent request, with P3 as the fallback.  

## When to Use  
When assessing email urgency based on predefined factual triggers (a-f) and their combinations.  

## Inputs / Expected Context  
- Observations of six binary facts:  
  - a: Service failure  
  - b: Customer business affected  
  - c: No workaround available  
  - d: Deadline stated  
  - e: Executive sender  
  - f: Urgent action requested  

## Workflow  
1. **Evaluate Condition 1**: Check if **a (service failure)** and **b (business impact)** are true. If **c (no workaround)** is also true, assign **P0**.  
2. **Evaluate Condition 2**: If Condition 1 is false, check if **d (deadline)** is paired with **e (executive)** or **f (urgent request)**. Assign **P1** if **d AND e** or **d AND f**, or **P0** if **a AND d** or **a AND e AND f**.  
3. **Default Rule**: If all conditions are false, assign **P3**.  

## Verification  
Confirm priority matches the first true condition in the evaluation order. Validate against explicit rules (e.g., **a + b** overrides **d + e/f**; **f** alone does not trigger **P0/P1** unless paired with **a/d**).  

## Constraints / Guardrails  
- **Order matters**: Higher-priority conditions (**a + b + c**) override lower ones (**d + e + f**).  
- **No standalone urgency**: **f (urgent request)** alone does not trigger **P0/P1** unless paired with **a/d**.  
- **Default strictness**: **P3** is applied only when all conditions are explicitly false.  

## Output  
A priority label (P0-P3) determined by the evaluation of ordered conditions and factual triggers.
