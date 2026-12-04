---
name: multi-select-gb12-r04
description: |
  Gift-Packing Skill for Profile-01 with reusable birthday check
---

# Gift-Packing Skill for Profile-01

## Purpose
Pack gift boxes according to conditional rules for Profile-01, with reusable birthday card inclusion logic.

## When to Use
When processing orders for Profile-01 that may require conditional item inclusion based on attributes like `birthday` or `gift_wrap`.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)

## Workflow
1. [reuse skill: check-birthday-include-c | when: `birthday: true` | provides: "Adds Birthday card (item `c`) to box"]
2. Check `gift_wrap` attribute:
   - If `gift_wrap: false`, avoid packing `e` (Decorative ribbon)
3. For other items (`a`, `b`, `d`, `f`, `x`, `y`):
   - No conclusive rules yet; require further data to determine conditions

## Verification
- Confirm item `c` is present only when `birthday: true` (via reuse reference)
- Ensure `e` is excluded when `gift_wrap: false`
- Validate that unresolved items (`a`, `b`, etc.) do not cause task failure through overpacking

## Constraints / Guardrails
- This skill relies on external `check-birthday-include-c` for birthday card logic
- Must not assume rules for unresolved items without evidence
- Avoid packing `e` when `gift_wrap: false` to prevent task failure

## Output
- A gift box containing:
  - `c` (Birthday card) if `birthday: true`
  - No `e` (Decorative ribbon) if `gift_wrap: false`
  - Other items based on unresolved conditional rules (may require further refinement)
