---
name: sequential-promotion-evaluation-framework
description: |
  Abstracts the shared pattern of evaluating promotions through ordered condition checks with unique fact assignments.
---

# Sequential Promotion Evaluation Framework

## Purpose
Define a structured approach for determining promotions by sequentially evaluating conditions with unique fact assignments, applying the first matching promotion or default if none match.

## When to Use
When implementing promotion logic that requires evaluating multiple conditions in a specific order, ensuring each fact is used exactly once across conditions.

## Inputs / Expected Context
- A set of six distinct facts (a-f) representing order attributes
- Three ordered conditions, each with unique fact combinations
- A default promotion to apply when no conditions match

## Workflow
1. Define three conditions in a specific evaluation order
2. Assign each condition a unique subset of the six facts
3. Evaluate conditions sequentially:
   a. Check if assigned facts for current condition are all true
   b. Apply the corresponding promotion if condition is met
4. If no conditions are met, apply the default promotion
5. Ensure all six facts are used exactly once across conditions

## Verification
Confirm that:
- Conditions are evaluated in the specified sequence
- Each fact is used in exactly one condition
- The first true condition determines the promotion
- Default is applied when all conditions fail

## Constraints / Guardrails
- Conditions must be evaluated in the defined order
- No fact can be reused across conditions
- Default promotion only applies when all conditions fail
- Each condition must have a unique combination of facts

## Output
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") determined by the first matching condition or default rule.
