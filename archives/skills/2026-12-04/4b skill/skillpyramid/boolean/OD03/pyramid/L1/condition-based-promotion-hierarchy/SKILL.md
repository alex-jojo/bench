---
name: condition-based-promotion-hierarchy
description: |
  A framework for evaluating promotions based on sequential condition checks, applying the first valid rule and defaulting to "No promotion" if none apply.
---

# Condition-Based Promotion Hierarchy  

## Purpose  
A high-level pattern for determining promotions through structured condition evaluation, ensuring the first applicable rule is applied.  

## When to Use  
- Promotion logic where conditions are prioritized in a fixed order.  
- Scenarios requiring a default fallback ("No promotion") when no conditions are met.  

## Inputs / Expected Context  
- A set of conditions (e.g., membership, app usage, subtotal, store-brand items, weekend orders).  
- A list of facts (a-f) representing the order's attributes.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: promotion logic requires sequential condition checks | provides: condition evaluation mechanism]  
1. The framework evaluates conditions in the specified order.  
2. The first valid condition triggers its associated promotion.  
3. If no conditions are true, the framework defaults to "No promotion".  

## Verification  
- Confirm the condition order matches the intended priority.  
- Validate that the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
