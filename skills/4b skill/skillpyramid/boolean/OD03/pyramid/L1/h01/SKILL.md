---
name: OD-od03-h01
description: |
  **Skill:**
---

**Skill:**  
Applies promotion rules based on customer order attributes using a condition evaluation framework.

**Observations:**  
- The example satisfies a, b, and c (0 prior orders, membership, app channel), triggering the first condition and applying "Double points".  
- The store-brand item (e) and Saturday (f) are untested in this case, so their potential effects remain unresolved.  

**Unresolved Alternatives:**  
- If a, b, or c is false, the promotion could depend on d (subtotal ≥200), e (store-brand item), or f (Saturday/Sunday).  
- The example does not test scenarios where d or e are true, so their impact on promotions is unknown.  

**Instance-Specific Guidance:**  
- Always check a, b, and c first. If all true, apply "Double points".  
- If a, b, or c is false, evaluate d (subtotal ≥200) or e (store-brand item) next.  
- If none apply, check f (Saturday/Sunday) or default to "No promotion".

# OD-od03-h01

## Purpose  
Applies promotion rules based on customer order attributes using a condition evaluation framework.

## When to Use  
- Promotion logic requiring prioritized condition checks.  
- Scenarios where a default fallback ("No promotion") is required when no conditions are met.  

## Inputs / Expected Context  
- A predefined sequence of conditions (e.g., membership, app usage, subtotal, store-brand items, weekend orders).  
- A list of facts (a-f) representing the order's attributes.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a, b, c, d, e, f | provides: promotion label]

## Verification  
- Confirm the condition order matches the intended priority.  
- Validate the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
