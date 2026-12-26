---
name: od09-h04
description: |
  Determines promotion for an order meeting facts a (first order), b (member), and f (Saturday) by reusing the shared condition-evaluation-sequence workflow
---

# Order Promotion Evaluation for a, b, f

## Purpose
Identifies the applicable promotion for an order that meets facts a (first order), b (member), and f (Saturday) by reusing the shared condition-evaluation-sequence workflow.

## When to Use
When evaluating promotions for orders that satisfy facts a, b, and f, with conditions checked in sequence (a-f) and the first true condition determining the outcome.

## Inputs / Expected Context
- Order facts: a (first order), b (member), f (Saturday)
- Promotion mappings (e.g., a → Double points, f → Free shipping)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
1. Delegate condition evaluation to the shared workflow in condition-evaluation-sequence
2. Apply the promotion from the first true condition in the evaluation sequence

## Verification
Confirm promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order (a-f).

## Constraints / Guardrails
- Must use the exact condition order from condition-evaluation-sequence
- Cannot override the shared workflow's logic
- Requires proper promotion mappings for each condition

## Output
The promotion applied based on the first true condition in the evaluation sequence (e.g., "Double points", "Free shipping")
