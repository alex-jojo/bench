---
name: od-od12-h15
description: |
  Evaluates promotion eligibility by reusing the "CNY 20 off" condition evaluation logic for consistent promotion application.
---

# Promotion Evaluation for OD-od12-h15

## Purpose
Determine the applicable promotion by reusing the standardized "CNY 20 off" condition evaluation logic to ensure consistency across order processing workflows.

## When to Use
When evaluating promotions for an order, delegate to the shared "CNY 20 off" condition evaluation skill to ensure priority-based condition checking (membership > app > subtotal).

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d are available | provides: promotion eligibility]
2. Based on the result of the shared skill, apply the corresponding promotion label:
   - If "CNY 20 off" is confirmed, apply it.
   - If "No promotion" is confirmed, apply it.
   - Other labels (e.g., "Free shipping") are not evaluated in this workflow.

## Verification
Confirm that promotion decisions are made using the shared condition evaluation logic. Validate that the skill does not independently implement condition checks.

## Constraints / Guardrails
- Only evaluates conditions `b`, `c`, and `d` as defined in the shared skill.
- Does not handle store-brand items (`e`) or weekend orders (`f`).
- Assumes the shared skill correctly implements the priority sequence (b > c > d).

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
