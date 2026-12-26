---
name: od-od10-h07
description: |
  Skill Induction for Instance H07 with condition evaluation reuse
---

# Skill Induction for Instance H07

## Purpose
Determine the promotion label based on ordered conditions and facts, using a reusable condition evaluation process.

## When to Use
When assessing promotions for orders with specific customer and order characteristics, including multiple facts and a default fallback.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: evaluating promotion conditions | provides: sequential condition checking]
2. Use the first true condition's promotion or default to "No promotion" if all conditions fail
3. Apply promotion rules specific to this instance (e.g., "Double points" for b AND c, "CNY 20 off" for d, "Free shipping" for e OR f)

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions are false
- Ensure promotion rules align with instance-specific mappings

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations
- Promotion rules are instance-specific and not reusable

## Output
The promotion label determined by the first true condition or the default
