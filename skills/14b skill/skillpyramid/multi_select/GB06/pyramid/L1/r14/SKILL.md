---
name: multi-select-gb06-r14
description: |
  Provisional Gift-Packing Skill with conditional item inclusion
---

# Provisional Gift-Packing Skill

## Purpose
Pack gift boxes with conditional item inclusion based on first_order status, delegating item selection to a shared atomic skill.

## When to Use
When processing gift box orders where first_order status is explicitly known, and other attributes may influence item selection.

## Inputs / Expected Context
- Order slip with first_order status
- Shelf items a (Tea), b (Cookies), d (Tasting sample)
- Potential influence from other attributes (unverified)

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
2. Seal the box after all required items are added

## Verification
Confirm the box contains exactly one unit each of a (Tea), b (Cookies), and d (Tasting sample) when first_order: true is detected in the order attributes. Verify no extraneous items are added based on this rule.

## Constraints / Guardrails
- Delegates item inclusion logic to conditional-first-order-items skill
- Does not consider other attributes like birthday, gift_wrap, or courier
- Only applies when first_order: true is explicitly confirmed
- Does not handle exclusion rules for other items

## Output
A gift box containing exactly one unit each of items a (Tea), b (Cookies), and d (Tasting sample) when first_order: true is detected, with sealing completed.
