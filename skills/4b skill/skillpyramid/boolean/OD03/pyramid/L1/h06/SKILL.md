---
name: OD-od03-h06
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: condition-evaluation-framework | when: fact f is true | provides: promotion evaluation framework]

**Unresolved Alternatives:**  
- If the order is a first order (a) and the customer is a member (b), the promotion could be **"Double points"**, but this depends on the evaluation order.  
- If the order includes a store-brand item (e), or the subtotal meets thresholds (d), or was placed via the app (c), the promotion could be **"CNY 20 off"**, but these are checked only if earlier conditions (f, a/b) are false.  

**Instance-Specific Guidance:**  
In this case, the order was placed on Saturday (f is true), so "Free shipping" applies. If the order were placed on a weekday, the first true condition would depend on a, b, c, d, or e.  

**Supporting Trajectory ID:** H06

# OD-od03-h06

## Purpose  
A specific promotion rule for weekend orders, leveraging a reusable framework for condition-based promotion evaluation.

## When to Use  
- Orders placed on Saturday or Sunday (fact f) requiring "Free shipping" as the primary promotion.  
- Scenarios where the framework's condition order (f, a, b, c, d, e) must be enforced.  

## Inputs / Expected Context  
- Fact f (order placed on weekend).  
- The condition-evaluation-framework with predefined condition order: f, a, b, c, d, e.  

## Workflow  
1. [reuse skill: condition-evaluation-framework | when: fact f is true | provides: promotion evaluation framework]  
2. The framework evaluates conditions in order: f (weekend), then a, b, c, d, e.  
3. Applies "Free shipping" if f is true; otherwise, falls back to the framework's default "No promotion".  

## Verification  
- Confirm the condition order matches the intended priority (f first).  
- Validate the default is only used when all conditions (f, a, b, c, d, e) are false.  

## Constraints / Guardrails  
- Conditions must be checked in the fixed order: f, a, b, c, d, e.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Free shipping", "Double points", "CNY 20 off", or "No promotion") based on the framework's evaluation.
