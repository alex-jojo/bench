---
name: multi-select-gb03-r08
description: |
  Provisional Skill for Gift Box Packing (Instance: R08) with conditional item inclusion
---

# Provisional Skill for Gift Box Packing (Instance: R08)

## Purpose
Pack gift boxes with items based on order attributes, reusing conditional logic for specific items

## When to Use
Used when packing gift boxes for orders with attributes like `gift_wrap`, `courier`, and `birthday`

## Inputs / Expected Context
- Current order attributes: `gift_wrap`, `courier`
- Shelf items available for inclusion
- Reuse reference to [reuse skill: conditional-item-inclusion | when: attribute checks | provides: item inclusion rules]

## Workflow
1. [reuse skill: conditional-item-inclusion | when: attribute checks | provides: item inclusion rules]
2. If `gift_wrap: true`, include items **a** (Tea) and **b** (Cookies) (uncertainty: may be standard items for gift wrapping)
3. Call `seal()` only when the box contains **a**, **b**, and any items from conditional-item-inclusion (no extras)

## Verification
- Confirm items from conditional-item-inclusion are included based on attributes
- Confirm **a** and **b** are included when `gift_wrap: true`
- Ensure no extra items are packed

## Constraints / Guardrails
- Only use conditional-item-inclusion for items **c**, **e**, and **f**
- **a** and **b** inclusion is provisional and may require additional validation
- Do not include **c**, **d**, **x**, or **y** unless explicitly required by other rules

## Output
A gift box containing items **a**, **b**, and any items from conditional-item-inclusion based on current order attributes
