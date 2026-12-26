---
name: multi-select-gb01-r13
description: |
  Provisional Gift-Packing Skill (Instance: R13) with core delegation
---

# Provisional Gift-Packing Skill (Instance: R13)

## Purpose
Pack gift box with profile-specific items (a, b, d) and delegate core attribute-driven inclusions (c, e, f) via [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier | provides: conditional item inclusions]

## When to Use
For order profiles with:
- `first_order` true (triggers a, d)
- `gift_wrap` true (triggers b, e)
- `courier` true (triggers f, excludes x)

## Inputs / Expected Context
- Order slip with `first_order`, `gift_wrap`, `courier` attributes
- Shelf items a, b, d, x
- Access to core-packing-rules for c, e, f

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier | provides: conditional item inclusions]
2. Pack **a (Tea)** and **d (Tasting sample)** if `first_order` is true
3. Pack **b (Cookies)** if `gift_wrap` is true
4. Avoid packing **x (Brand sticker)** when `courier` is true
5. Seal only when all required items (a, b, d, c, e, f as applicable) are present and no unneeded items (x) are included

## Verification
- Confirm presence of:
  - **c** when `birthday` is true (via core rules)
  - **e** when `gift_wrap` is true (via core rules)
  - **f** when `courier` is true (via core rules)
  - **a, d** when `first_order` is true
  - **b** when `gift_wrap` is true
- Confirm absence of **x** when `courier` is true
- Ensure no extra copies of any item

## Constraints / Guardrails
- Only handles items a, b, d, x (others via core rules)
- Requires core-packing-rules to be available
- Must not include x when courier is true
- Does not validate attribute logic for c, e, f (delegated)

## Output
Gift box containing:
- 1×a (if first_order true)
- 1×b (if gift_wrap true)
- 1×d (if first_order true)
- 1×c (if birthday true, via core)
- 1×e (if gift_wrap true, via core)
- 1×f (if courier true, via core)
- No x when courier is true
