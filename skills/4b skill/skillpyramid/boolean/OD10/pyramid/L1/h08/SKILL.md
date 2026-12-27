---
name: OD-od10-h08
description: |
  **Skill:**
---

**Skill:**  
In this instance, if the three conditions (each using two unique facts) are all false, the default promotion is "No promotion". The conditions are structured as:  
1. **a AND c** (first order AND app order) → false  
2. **b AND d** (membership AND subtotal ≥ 200) → false  
3. **e AND f** (store-brand item AND weekend) → false  

**Observations:**  
- The customer is a "Member" (b is true), but the conditions **b AND d** (membership AND subtotal ≥ 200) are false because the subtotal is 86 (d is false).  
- The order was placed on Saturday (f is true), but **e AND f** (store-brand AND weekend) is false because the product brands are third-party (e is false).  
- All three conditions are false, so the default "No promotion" applies.  

**Untested Possibility:**  
If the conditions were structured differently (e.g., using OR instead of AND), the outcome might vary. However, based on this example, the current conditions are explicitly false.  

**Instance-Specific Guidance:**  
Check if the three conditions (a/c, b/d, e/f) are all false. If so, apply "No promotion". Otherwise, use the first true condition.

# OD-od10-h08

## Purpose
A specific case of promotion determination using sequential condition evaluation with AND logic, ensuring all six facts are used exactly once.

## When to Use
- When evaluating promotions based on three sequential conditions with AND logic
- When each condition uses two distinct facts (a/c, b/d, e/f)
- When the default promotion is "No promotion" if all conditions are false

## Inputs / Expected Context
- Three conditions: (a AND c), (b AND d), (e AND f)
- Default promotion value: "No promotion"
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions (a/c, b/d, e/f) with AND logic | provides: promotion determination using first true condition or default]

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order
- Verify the default promotion applies when all conditions are false

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
