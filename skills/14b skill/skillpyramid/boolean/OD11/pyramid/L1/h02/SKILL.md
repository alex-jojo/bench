---
name: OD-od11-h02
description: |
  **Provisional Skill for Instance H02**
---

# Provisional Skill for Instance H02  

## Purpose  
Determine the applicable promotion for a customer's order when specific facts (b, ¬c, ¬d, ¬f) are present, delegating evaluation to a shared promotion condition logic.  

## When to Use  
When the customer is a **Member** (b), the order was placed via **Website** (¬c), has a **subtotal < CNY 200** (¬d), and was placed on a **weekday** (¬f).  

## Inputs / Expected Context  
- Six boolean facts:  
  - a (first order)  
  - b (member: true)  
  - c (app: false)  
  - d (subtotal ≥ CNY 200: false)  
  - e (store-brand item: unknown)  
  - f (weekend order: false)  
- Predefined promotion conditions and order (managed by the shared skill).  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]  
2. Use the shared skill to evaluate the six facts against the predefined condition order.  
3. If no conditions are met, the default "No promotion" is applied.  

## Verification  
Confirm the shared skill returns "No promotion" when:  
- b is true, c is false, d is false, f is false, and other facts (a, e) do not trigger higher-priority conditions.  

## Constraints / Guardrails  
- This skill assumes the input facts (b, ¬c, ¬d, ¬f) are true.  
- The shared skill must be updated if condition priorities or labels change.  

## Output  
The promotion label determined by the shared evaluation (e.g., "No promotion" in this context).
