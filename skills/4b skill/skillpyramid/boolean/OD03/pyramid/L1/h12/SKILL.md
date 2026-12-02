---
name: OD-od03-h12
description: |
  Applies "CNY 20 off" promotion when customer is a member (b) and order placed via app (c), using the condition-evaluation-framework for sequential condition checks.
---

# OD-od03-h12: Member-App Promotion

## Purpose  
Applies "CNY 20 off" promotion when customer is a member and order placed via app, leveraging a reusable condition evaluation framework.

## When to Use  
- Promotion logic requiring prioritized condition checks.  
- Scenarios where "CNY 20 off" applies specifically to member-app orders.  

## Inputs / Expected Context  
- A predefined sequence of conditions (e.g., membership, app usage).  
- Facts (a-f) representing the order's attributes.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: checking conditions for promotion | provides: sequential condition evaluation]  
1. Evaluate conditions in order.  
2. Apply "CNY 20 off" if customer is a member (b) and order placed via app (c).  
3. Default to "No promotion" if no conditions are met.  

## Verification  
- Confirm the condition order matches the intended priority.  
- Validate the default is only used when all conditions fail.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
