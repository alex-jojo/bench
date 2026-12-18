---
name: OD-od02-h15
description: |
  Applies "Double points" promotion for first-time app orders on weekends using shared condition-evaluation logic.
---

# OD-od02-h15 Promotion Rule

## Purpose
Applies "Double points" promotion when the customer's first order (a) is true, using shared condition-evaluation logic.

## When to Use
For first-time customers placing orders through the app on weekends.

## Inputs / Expected Context
- Customer's first order (a)
- Order placed through app (c)
- Order placed on Saturday/Sunday (f)
- Three ordered conditions using all six facts (a, b, c, d, e, f) exactly once

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: a, c, f | provides: promotion decision]
2. If the promotion decision is "Double points", apply it.
3. If no conditions are met, default to "No promotion".

## Verification
Confirm promotion is "Double points" when a is true, and "No promotion" otherwise. Validate condition order and fact usage.

## Constraints / Guardrails
- Must use shared condition-evaluation logic for consistency
- Cannot override promotion decisions from the shared skill
- Requires proper condition ordering in the referenced skill

## Output
Promotion label: "Double points" (when a is true) or "No promotion" (when no conditions are met)
