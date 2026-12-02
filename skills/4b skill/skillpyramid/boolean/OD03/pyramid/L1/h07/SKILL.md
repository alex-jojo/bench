---
name: OD-od03-h07
description: |
  Evaluates promotion eligibility based on order attributes using a condition-checking framework.
---

# OD-od03-h07: Promotion Evaluation for First-Order App Users

## Purpose  
Determines the applicable promotion for a first-order app user based on sequential condition checks, leveraging a reusable evaluation framework.

## When to Use  
- Orders placed via the app by first-time customers.  
- Scenarios requiring prioritized condition checks with a default fallback.  

## Inputs / Expected Context  
- Order attributes: first-order (a), app order (c), subtotal (d), store-brand item (e), weekend (f).  
- Promotion conditions hierarchy: a and c → d → e → f → default.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a and c are true | provides: sequential condition checks with default fallback]  
1. Delegate promotion evaluation to the framework using the defined condition hierarchy.  
2. The framework checks conditions in order (a and c → d → e → f) and applies the first valid rule.  
3. If no conditions are met, defaults to "No promotion".  

## Verification  
- Confirm the condition order matches the intended promotion priority.  
- Validate the framework correctly applies the default when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in the specified order (a and c first).  
- No overlapping rules within the same hierarchy.  
- The default "No promotion" is only used when all conditions are false.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the framework's evaluation.
