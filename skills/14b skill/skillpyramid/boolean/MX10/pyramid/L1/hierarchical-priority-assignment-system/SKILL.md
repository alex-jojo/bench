---
name: Hierarchical-Priority-Assignment-System
description: |
  A structured framework for evaluating email urgency based on ordered conditions (a+b+c > d+e+f > default P3) with explicit priority mappings and exception handling.
---

# Hierarchical Priority Assignment System  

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
1. **Evaluate Condition 1**: Check if a + b (service failure + business impact) are true. If c (no workaround) is also true, assign **P0**.  
2. **Evaluate Condition 2**: If Condition 1 is false, check if d (deadline) + e (executive) or d + f (deadline + urgent request) are true. Assign **P1** if d + e/f, or **P0** if a + d/e/f.  
3. **Default Rule**: If all conditions are false, assign **P3**.  

## Verification  
Confirm priority matches the first true condition in the evaluation order. Validate against explicit rules (e.g., a + b overrides d + e/f).  

## Constraints / Guardrails  
- **Order matters**: Higher-priority conditions (a+b+c) override lower ones (d+e+f).  
- **No standalone urgency**: f (urgent request) alone does not trigger P0/P1 unless paired with a/d.  
- **Default strictness**: P3 is applied only when all conditions are explicitly false.  

## Output  
A priority label (P0-P3) determined by the evaluation of ordered conditions and factual triggers.
