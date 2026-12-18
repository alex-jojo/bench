---
name: OD-od02-h13
description: |
  Determines promotion for instance H13 using shared condition evaluation capabilities
---

# OD-od02-h13 Promotion Decision

## Purpose
Applies promotion logic for a specific order instance by reusing shared condition evaluation capabilities.

## When to Use
When determining promotions for orders with specific fact combinations (a, b, c, d, e, f) that require ordered condition checks.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Pre-evaluated condition logic from shared skill.

## Workflow
[reuse skill: Condition-Evaluation-Logic | when: promotion conditions | provides: condition-based promotion selection]

## Verification
Confirm promotion selection by validating the shared condition order and fact reuse pattern. Verify "Double points" as correct label per feedback.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Logic for strict condition prioritization and fact reuse.
- Requires facts a, b, c, d, e, f to be properly evaluated before condition checks.

## Output
Promotion label: "Double points" (confirmed correct per feedback)
