---
name: OD-od03-h20
description: |
  Determines the correct promotion ("Double points") when the order includes a store-brand item and meets specific condition priorities.
---

# OD-od03-h20 Promotion Logic

## Purpose  
Identify the promotion "Double points" when the order includes a store-brand item and the condition hierarchy prioritizes this rule over others.

## When to Use  
- Orders with store-brand items that meet condition priority rules.  
- Scenarios where "Double points" is the first valid condition in the evaluation sequence.  

## Inputs / Expected Context  
- A predefined condition hierarchy (e.g., e > d > f).  
- Facts about the order (a-f).  

## Workflow  
[reuse skill: condition-evaluation-framework | when: evaluating promotion conditions | provides: sequential condition checks and promotion application]  
The framework evaluates conditions in the specified order, applying "Double points" when the order includes a store-brand item (**e**) and no higher-priority conditions (like "Free shipping" on weekends) are met.  

## Verification  
- Confirm the condition order prioritizes **e** over **d** and **f**.  
- Validate the framework correctly defaults to "No promotion" when no conditions apply.  

## Constraints / Guardrails  
- Condition hierarchy must prioritize **e** as the first valid rule.  
- No conflicting rules in the condition sequence.  
- Framework must explicitly define the default fallback.  

## Output  
The promotion label "Double points" if the order includes a store-brand item and no higher-priority conditions are met; otherwise, "No promotion".
