---
name: od-11-h19
description: |
  Applies "Double points" promotion when condition a (first order) is met, leveraging shared condition evaluation logic
---

# Double Points Promotion Logic

## Purpose
Applies the "Double points" promotion specifically when a customer's first order (condition a) is true, leveraging shared condition evaluation logic.

## When to Use
When a customer's first order (a) is true and the promotion selection follows the shared condition evaluation framework.

## Inputs / Expected Context
- Condition a (first order) must be true
- Reuse of shared condition evaluation logic from condition-evaluation-logic

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion selection]
2. If condition a is true, apply "Double points" promotion
3. If condition a is false, let shared logic handle other conditions

## Verification
Confirm "Double points" is applied when condition a is true and other conditions are false. Validate shared logic handles fallbacks correctly.

## Constraints / Guardrails
- Only applies when condition a is true
- Relies on shared logic for condition ordering and default behavior
- Does not handle promotions other than "Double points"

## Output
"Double points" promotion when condition a is true, otherwise follows shared logic results
