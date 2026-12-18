---
name: od-od01-h08
description: |
  Applies "Double points" promotion when store-brand item (fact e) is the first true condition in the evaluation sequence, using shared condition-checking logic.
---

# OD-od01-h08: Double Points Promotion Rule

## Purpose
Applies the "Double points" promotion when a store-brand item (fact e) is the first true condition in the evaluation sequence, using shared condition-checking logic.

## When to Use
When determining promotions based on order facts d (subtotal ≥200), e (store-brand), and f (weekend) in a specific evaluation order, with fact e as the prioritized trigger for "Double points".

## Inputs / Expected Context
- Fact e: Order includes store-brand item
- Condition order: d → e → f (as defined in evaluate-promotion-conditions)
- Promotion mapping: e → "Double points"

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: conditions d, e, f | provides: first true condition result]
2. If the first true condition is fact e (store-brand item), apply "Double points".
3. If fact e is not the first true condition, return the result from evaluate-promotion-conditions.

## Verification
Confirm "Double points" is applied when fact e is the first true condition in the evaluation sequence. Validate fallback behavior when e is not prioritized.

## Constraints / Guardrails
- Relies on evaluate-promotion-conditions for condition ordering and default logic
- Only applies "Double points" when fact e is the first true condition
- Cannot override promotion mappings defined in evaluate-promotion-conditions

## Output
The promotion label "Double points" if fact e is the first true condition, otherwise the result from evaluate-promotion-conditions.
