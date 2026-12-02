---
name: OD-od03-h02
description: |
  Determines promotion based on condition hierarchy, delegating to a reusable evaluation framework.
---

# OD-od03-h02: Condition-Based Promotion Logic

## Purpose  
Applies "Free shipping" when the customer is a Member (b) and the order is placed on a weekend (f), delegating condition checks to a reusable framework.

## When to Use  
- Promotion logic requiring prioritized condition checks.  
- Scenarios where "Free shipping" applies to Members on weekends.  

## Inputs / Expected Context  
- A predefined sequence of conditions (e.g., membership, app usage, subtotal, store-brand items, weekend orders).  
- A list of facts (a-f) representing the order's attributes.  

## Workflow  
1. [reuse skill: condition-evaluation-framework | when: check conditions in order | provides: promotion decision]  
2. The framework evaluates conditions sequentially, applying the first valid rule (e.g., b and f for "Free shipping").  
3. If no conditions are met, defaults to "No promotion".  

## Verification  
- Confirm the condition order matches the intended priority (e.g., b and f first).  
- Validate the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
