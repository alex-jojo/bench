---
name: od-od02-h14
description: |
  Applies "Double points" promotion when fact f is the first true condition via Condition-Evaluation-Logic.
---

# od-od02-h14: Double Points on Weekend Orders

## Purpose
Applies the "Double points" promotion when fact f (weekend order) is the first true condition in the evaluation sequence.

## When to Use
When evaluating promotions and fact f is determined to be the first true condition through Condition-Evaluation-Logic.

## Inputs / Expected Context
- The Condition-Evaluation-Logic skill must have already executed to identify fact f as the first true condition.
- Six boolean facts (a, b, c, d, e, f) must be available for evaluation.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: fact f is true | provides: promotion selection]
2. Confirm fact f is the first true condition in the evaluation sequence.
3. Apply "Double points" promotion if fact f is the first true condition.
4. If fact f is not the first true condition, revert to default promotion logic from Condition-Evaluation-Logic.

## Verification
Validate that "Double points" is applied only when fact f is the first true condition. Confirm Condition-Evaluation-Logic correctly identifies fact f's priority.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Logic to enforce condition ordering and fact reuse.
- Cannot apply "Double points" if fact f is not the first true condition.
- Assumes Condition-Evaluation-Logic has already validated fact f's status.

## Output
Promotion label: "Double points" (if fact f is first true condition) or default promotion from Condition-Evaluation-Logic.
