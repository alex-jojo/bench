---
name: multi-select-gb05-r10
description: |
  Gift-Packing Skill (Instance-specific observations) with conditional item inclusion
---

# Gift-Packing Skill (Instance-specific observations)

## Purpose
Pack required items a (Tea) and b (Cookies) while delegating conditional inclusion of standard gift items (c, e, f) to a reusable logic module.

## When to Use
During gift box packing for orders with `member = true`, `first_order = false`, and `courier = true` (as observed in trajectory R10).

## Inputs / Expected Context
- Order attributes: `birthday = false`, `member = true`, `first_order = false`, `gift_wrap = false`, `courier = true`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), x (Brand sticker), y (Coaster)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** first (each earns 1 reward on first successful pack).
2. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes for c, e, f | provides: standard gift item inclusion based on attributes]
3. Do not assume inclusion of **d (Tasting sample)** or **f (Extra cushioning pad)** without further evidence.

## Verification
- Confirm **a** and **b** are included (rewarded)
- Confirm **c, e, f** are included only if their respective attributes (`birthday`, `gift_wrap`, `courier`) are true via the `conditional-gift-item-inclusion` module
- Ensure no extraneous items (d, x, y) are included without explicit rules

## Constraints / Guardrails
- Items not rewarded (e.g., `c`, `e`, `x`, `y`) may be extraneous or conditionally required (untested)
- **No definitive rules** derived from a single example; alternative explanations remain open
- This skill relies on `conditional-gift-item-inclusion` for standard gift item logic

## Output
A sealed box containing:
- **a (Tea)** and **b (Cookies)** (always included)
- **c, e, f** (included conditionally based on attributes via `conditional-gift-item-inclusion`)
- No other items unless explicitly required by additional rules
