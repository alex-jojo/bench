---
name: od-od09-h09
description: |
  Applies "Double points" promotion for store-brand items using shared condition evaluation
---

# Promotion Determination for Store-Brand Items

## Purpose
Applies the "Double points" promotion when a store-brand item is present, leveraging a standardized condition evaluation workflow.

## When to Use
When evaluating promotions for orders containing store-brand items, using the shared condition-checking mechanism.

## Inputs / Expected Context
- Order data including facts a-f (first order, membership, app, subtotal ≥200, store-brand item, weekend)
- Access to the condition-evaluation-sequence skill for standardized condition checking

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked | provides: first true condition's promotion]

## Verification
Confirm that "Double points" is applied when e is the first true condition in the evaluation sequence. Validate that the condition-evaluation-sequence skill correctly identifies e as the determining factor.

## Constraints / Guardrails
- Relies on the condition-evaluation-sequence skill maintaining the a-f condition order
- Only applies "Double points" when e is the first true condition
- Requires proper input data for all six facts (a-f)

## Output
The promotion applied based on the condition evaluation sequence, with priority given to store-brand items when they meet the evaluation criteria
