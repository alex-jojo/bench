---
name: multi-select-gb12-r05
description: |
  Provisional Skill for Gift Box Packing with Birthday Check
---

# Provisional Skill for Gift Box Packing with Birthday Check

## Purpose
Pack items a (Tea), b (Cookies), and d (Tasting sample) when `first_order` is true, while reusing a shared skill to conditionally include item c (Birthday card) based on the `birthday` attribute.

## When to Use
When the order has `first_order: true` and requires conditional inclusion of item c (Birthday card) based on `birthday: true`.

## Inputs / Expected Context
- Order slip with `first_order` and `birthday` attributes.
- Shelf items a (Tea), b (Cookies), d (Tasting sample), and c (Birthday card).

## Workflow
1. [reuse skill: check-birthday-include-c | when: birthday: true | provides: add item c].
2. If `first_order` is **true**, pack one unit of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
3. Seal the box only when exactly one unit of each required item is present and no others.

## Verification
- Confirm item c is present **only when** `birthday: true` (handled by reused skill).
- Verify items a, b, d are included **only when** `first_order: true`.
- Ensure no extra items are packed.

## Constraints / Guardrails
- This rule is based on a single successful example (R05) where `first_order` was true.
- No evidence of interactions between `first_order` and other attributes like `member` or `gift_wrap`.
- Does not handle item c logic directly; relies entirely on the reused skill.

## Output
- A box containing items a, b, d (if `first_order: true`) and item c (if `birthday: true`).
- Task success depends on correct inclusion of required items and absence of extras.
