---
name: multi-select-gb01-r09
description: |
  Provisional Gift-Packing Skill with Conditional Inclusion Delegation
---

# Provisional Gift-Packing Skill with Conditional Inclusion Delegation

## Purpose
Pack gift boxes for first-time orders while delegating conditional item inclusion to a dedicated atomic skill.

## When to Use
Triggered when `first_order` is true and gift wrapping is requested (`gift_wrap=true`).

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `gift_wrap` (boolean)
- Access to shelf items `a` (Tea), `b` (Cookies)
- Access to `conditional-item-inclusion` skill for handling `c`, `e`, and `f`

## Workflow
1. When `first_order` is true, pack one unit each of `a` (Tea) and `b` (Cookies).
2. [reuse skill: conditional-item-inclusion | provides: conditional inclusion of `c` (Birthday card), `e` (Decorative ribbon), and `f` (Extra cushioning pad) based on `birthday`, `gift_wrap`, and `courier` attributes]
3. Seal the box only after all required items are packed.

## Verification
- Confirm `a` and `b` are present when `first_order=true`.
- Verify `conditional-item-inclusion` ensures `c`, `e`, and `f` are included based on their respective attributes.
- Ensure no extraneous items are added beyond what is handled by the delegated skill.

## Constraints / Guardrails
- Only handles `a` and `b` directly; all other item inclusions are delegated.
- Does not override rules from `conditional-item-inclusion` for `c`, `e`, or `f`.
- Assumes `conditional-item-inclusion` is available and correctly implemented.

## Output
A gift box containing `a`, `b`, and any conditionally included items (`c`, `e`, or `f`) based on order attributes, with no extraneous items.
