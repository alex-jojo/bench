---
name: sequential-promotion-evaluation
description: |
  Abstract pattern for evaluating promotions through ordered condition checks
---

# Sequential Promotion Evaluation Pattern

## Purpose
Define the general approach for determining applicable promotions by sequentially evaluating three conditions, applying the first matching promotion, and defaulting to "No promotion" if all conditions fail

## When to Use
When designing or analyzing promotion logic systems that require structured, ordered condition evaluation for customer orders

## Inputs / Expected Context
- Defined promotion conditions with specific fact combinations
- Ordered priority of conditions
- Default promotion rule for when all conditions fail

## Workflow
1. Establish three distinct conditions with unique fact combinations
2. Evaluate conditions in strict order (Condition 1 → Condition 2 → Condition 3)
3. Apply the first promotion that matches a true condition
4. If no conditions are true, apply the default "No promotion"

## Verification
Ensure conditions are evaluated in the specified order and that the first true condition determines the promotion outcome

## Constraints / Guardrails
- Conditions must be mutually exclusive in their fact combinations
- Evaluation must stop after the first true condition is found
- Default promotion should only be used when all conditions explicitly fail
- Condition order determines promotion priority

## Output
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") determined by the first true condition in the evaluation sequence
