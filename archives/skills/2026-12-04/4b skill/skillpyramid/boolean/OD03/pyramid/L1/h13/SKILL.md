---
name: OD-od03-h13
description: |
  A specific order scenario applying the condition-evaluation-framework to determine promotions based on app usage, subtotal, and store-brand items.
---

# OD-od03-h13

## Purpose  
A concrete application of the condition-evaluation-framework to determine promotions for an order with specific attributes.

## When to Use  
- Orders placed via the app (c) with a subtotal ≥ CNY 200 (d) and containing a store-brand item (e).  
- Scenarios where the framework's sequential condition checking is needed.  

## Inputs / Expected Context  
- The framework's condition sequence: (c AND d), e, f.  
- The default promotion: "No promotion".  

## Workflow  
[reuse skill: condition-evaluation-framework | when: (c AND d), e, f | provides: promotion label]  
The framework evaluates the conditions in order and applies the first valid rule, defaulting to "No promotion" if none apply.

## Verification  
- Confirm the condition order matches the intended priority.  
- Validate the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in the specified order.  
- The framework's parameters must include the correct conditions and default.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
