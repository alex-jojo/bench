---
name: OD-od02-h11
description: |
  Applies promotion logic for orders containing store-brand items placed on weekends with subtotals below CNY 200 and non-member customers using shared condition evaluation.
---

# OD-od02-h11

## Purpose
Applies promotion logic for orders containing store-brand items placed on weekends with subtotals below CNY 200 and non-member customers using shared condition evaluation.

## When to Use
When evaluating promotions for orders meeting the criteria: store-brand item (e), weekend placement (f), subtotal < CNY 200 (d is false), and non-member (b is false).

## Inputs / Expected Context
- Boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Promotion conditions: e (store-brand), f (weekend), and default logic.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: e and f are true | provides: condition-based promotion selection]
2. If no conditions trigger, default to "No promotion" as per shared logic.

## Verification
Confirm promotion selection by validating the reuse of condition evaluation logic and ensuring default applies when no conditions are met.

## Constraints / Guardrails
- Prioritizes conditions in strict order as defined in Condition-Evaluation-Logic.
- Ensures facts e and f are used in conditions, with d and b as false.

## Output
Promotion label: "No promotion" (default) if conditions e and f do not map to specific promotions.
