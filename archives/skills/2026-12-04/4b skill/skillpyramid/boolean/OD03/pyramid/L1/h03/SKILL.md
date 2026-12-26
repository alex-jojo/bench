---
name: OD-od03-h03
description: |
  A condition-based promotion evaluator that delegates to a reusable framework for sequential condition checks.
---

# OD-od03-h03: Condition-Based Promotion Evaluator

## Purpose  
A system for determining promotions based on sequential condition checks, leveraging a reusable framework for structured evaluation.

## When to Use  
- Promotion logic requiring prioritized condition checks.  
- Scenarios where a default fallback ("No promotion") is required when no conditions are met.  

## Inputs / Expected Context  
- A predefined sequence of conditions (e.g., membership, app usage, subtotal, store-brand items, weekend orders).  
- A list of facts (a-f) representing the order's attributes.  

## Workflow  
1. [reuse skill: condition-evaluation-framework | when: evaluating conditions in order | provides: sequential condition evaluation with default]  
2. Apply the promotion associated with the first true condition.  
3. If no conditions are true, default to "No promotion".  

## Verification  
- Confirm the condition order matches the intended priority.  
- Validate the default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in a fixed, unchanging order.  
- No overlapping or conflicting rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
