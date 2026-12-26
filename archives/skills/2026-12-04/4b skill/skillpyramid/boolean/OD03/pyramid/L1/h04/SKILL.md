---
name: OD-od03-h04
description: |
  Evaluates promotions for an order based on condition hierarchy, leveraging a reusable framework for sequential condition checks.
---

# OD-od03-h04 Promotion Evaluation

## Purpose  
Applies the first valid condition from a predefined hierarchy to determine the promotion, using a reusable evaluation framework.

## When to Use  
- Orders with multiple potential promotions based on sequential conditions.  
- Scenarios requiring prioritized condition checks with a fallback to "No promotion".  

## Inputs / Expected Context  
- A sequence of conditions (e.g., d: subtotal ≥200, e: store-brand item, f: Saturday).  
- The order's attributes (a-f) to evaluate against the conditions.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: conditions d, e, f in order | provides: first valid promotion]  
The framework evaluates the conditions in the specified sequence (d: subtotal ≥200, e: store-brand item, f: Saturday) and applies the first valid promotion. If no conditions are met, it defaults to "No promotion".  

## Verification  
- Confirm the condition order matches the intended priority (d → e → f).  
- Validate the framework correctly applies the first valid condition and defaults appropriately.  

## Constraints / Guardrails  
- Conditions must be checked in the exact order specified (d, e, f).  
- No conflicting rules within the same hierarchy.  
- The framework's default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
