---
name: od-od11-h11
description: |
  Determine promotion for first-time orders using shared condition evaluation
---

# First-Order Promotion Selection

## Purpose  
Delegate promotion selection for first-time orders (a) to the shared promotion-condition-evaluation skill, which prioritizes condition a as the highest priority trigger.

## When to Use  
When the customer's first order (a) is true, and the promotion selection needs to follow the predefined condition evaluation order with "Double points" as the highest priority.

## Inputs / Expected Context  
- Boolean fact a (prior_completed_orders = 0)  
- All six boolean facts (a, b, c, d, e, f)  
- Predefined condition order and promotion mappings  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: condition a is true | provides: promotion label selection]  
2. The shared skill evaluates conditions in fixed order, with a being the first checked condition.  

## Verification  
Confirm the promotion is "Double points" when a is true, and no other conditions override it due to the fixed evaluation order in the shared skill.  

## Constraints / Guardrails  
- Must ensure the shared skill's condition order prioritizes a as the first check  
- No local logic for promotion selection; all evaluation is delegated  

## Output  
The promotion label "Double points" when a is true, determined through the shared promotion-condition-evaluation skill.
