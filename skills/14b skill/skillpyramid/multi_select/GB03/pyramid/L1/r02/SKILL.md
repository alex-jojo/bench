---
name: multi-select-gb03-r02
description: |
  Provisional Gift-Packing Skill with Conditional Inclusion Delegation
---

# Provisional Gift-Packing Skill

## Purpose
Pack core gift items (Tea and Cookies) and delegate conditional item inclusion to a shared skill based on order attributes.

## When to Use
Used when packing gift boxes that always include Tea and Cookies, with optional additions based on order attributes like birthday, gift wrapping, or courier delivery.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `e` (Decorative ribbon), `f` (Extra cushioning pad)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** first, as their inclusion is always required and earned rewards in this episode.
2. [reuse skill: conditional-item-inclusion | when: evaluating birthday, gift_wrap, courier attributes | provides: conditional inclusion of c, e, f]
3. Seal the box **only** when it contains exactly one unit of `a` and `b` plus any items determined by the conditional-item-inclusion skill.

## Verification
- Confirm `a` and `b` are always included.
- Verify that `c`, `e`, and `f` are included only when their respective order attributes (`birthday`, `gift_wrap`, `courier`) are true via the conditional-item-inclusion skill.
- Ensure no additional items are packed beyond those determined by the shared skill.

## Constraints / Guardrails
- This skill only handles Tea, Cookies, and items managed by the conditional-item-inclusion skill.
- Items like `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) are excluded unless explicitly required by other skills.
- The shared skill's output must be validated against current order attributes.

## Output
A sealed gift box containing Tea, Cookies, and any conditional items (Birthday card, Decorative ribbon, Extra cushioning pad) determined by the `conditional-item-inclusion` skill based on order attributes.
