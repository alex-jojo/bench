---
name: OD-od03-h17
description: |
  Evaluates promotions based on condition hierarchy using a reusable framework.
---

# OD-od03-h17: Subtotal and Weekend Promotion

## Purpose  
Applies "CNY 20 off" when subtotal meets threshold and order is on weekend, using a shared condition evaluation framework.

## When to Use  
- Orders with subtotal ≥ CNY 200 placed on Saturday or Sunday.  
- Scenarios requiring condition-based promotion with explicit priority rules.  

## Inputs / Expected Context  
- Subtotal ≥ CNY 200 (d)  
- Order placed on Saturday/Sunday (f)  
- Condition evaluation framework for sequential rule checks  

## Workflow  
[reuse skill: condition-evaluation-framework when: d and f provides: promotion]  
The framework checks conditions in priority order (d > f) and applies "CNY 20 off" for subtotal ≥ CNY 200.  

## Verification  
- Confirm framework checks d before f as specified.  
- Validate "CNY 20 off" is correctly associated with condition d.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (d > f).  
- "Free shipping" is excluded per feedback rules.  
- Default "No promotion" only applies when both d and f are false.  

## Output  
"CNY 20 off" if subtotal ≥ CNY 200 and order is on weekend; otherwise "No promotion".
