---
name: multi-select-gb09-r05
description: |
  Gift-Packing Skill (Instance-specific) with reuse for courier cushioning
---

# Gift-Packing Skill (Instance-specific)

## Purpose
Pack gift items according to order attributes, with reuse for courier-specific cushioning.

## When to Use
When processing a gift-packing task with known order attributes (birthday, gift_wrap, courier, etc.).

## Inputs / Expected Context
- Order attributes (birthday, gift_wrap, courier, member, first_order)
- Shelf inventory of items a-y

## Workflow
1. **Check order attributes**: Confirm `birthday`, `gift_wrap`, `courier`, etc.
2. **Pack required items**:
   - Always include `c` (Birthday card) if `birthday: true`.
   - Avoid `x` (Brand sticker) under all conditions.
   - Consider `e` (Decorative ribbon) if `gift_wrap: true` (untested in this case).
   - [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: pack item f if required]
3. **Seal** only when all required items are present **and no unneeded items** (e.g., `x`).

## Verification
- Confirm that item `c` is present when `birthday: true`.
- Ensure item `x` is excluded in all cases.
- Verify item `f` is included when `courier: true` via the reused skill.

## Constraints / Guardrails
- This skill only applies to gift-packing tasks with known order attributes.
- Does not handle other items or conditions beyond the explicitly mentioned rules.
- Relies on the `pack-extra-cushioning-pad-for-courier` skill for item `f` logic.

## Output
- A gift box containing required items based on order attributes, with item `f` included if `courier: true`.
