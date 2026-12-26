---
name: multi-select-gb07-r01
description: |
  Gift Box Packing Policy (Instance-Specific) with Conditional Item Reuse
---

# Gift Box Packing Policy (Instance-Specific) with Conditional Item Reuse

## Purpose
Pack items a (Tea), b (Cookies), and d (Tasting sample) while reusing a shared atomic capability to conditionally include items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad).

## When to Use
When processing order profiles with birthday, gift_wrap, or courier attributes set to true (as observed in R01).

## Inputs / Expected Context
Order slip with attributes: `birthday` (bool), `gift_wrap` (bool), `courier` (bool)

## Workflow
1. Pack items **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** in any order (as per R01).
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: conditional packing of items c, e, or f based on order attributes]
3. Seal the box when all required items are included (no extra items).

## Verification
- Items **a, b, d** are present in all observed cases.
- Item **c (Birthday card)** is present only when `birthday` is true.
- Item **e (Decorative ribbon)** is present only when `gift_wrap` is true.
- Item **f (Extra cushioning pad)** is present only when `courier` is true.
- Items **x (Brand sticker)** and **y (Coaster)** are never included.

## Constraints / Guardrails
- Do not pack items **x, y** or extra copies of **a, b, d, c, e, f**.
- Only one unit of each required item is allowed.
- The reuse reference must be called exactly once per episode.

## Output
A box containing exactly one unit of items **a, b, d** plus any of **c, e, f** based on true attributes of the order.
