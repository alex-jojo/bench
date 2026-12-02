---
name: OD-od03-h09
description: |
  Determines promotion based on sequential condition checks using a reusable evaluation framework.
---

# OD-od03-h09: Condition-Based Promotion Logic

## Purpose  
Applies promotions based on a prioritized sequence of conditions using a reusable evaluation framework.

## When to Use  
- Promotion logic requiring prioritized condition checks.  
- Scenarios where a default fallback ("No promotion") is required when no conditions are met.  

## Inputs / Expected Context  
- A predefined sequence of conditions (a: first order, f: weekend, d: subtotal ≥ CNY 200).  
- A list of facts (a-f) representing the order's attributes.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a, f, d | provides: promotion label]  

## Verification  
- Confirm the condition order matches the intended priority (a → f → d).  
- Validate the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
