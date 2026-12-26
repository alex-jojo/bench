---
name: multi-select-gb09-r14
description: |
  Gift-Packing Skill for Store Profile with Courier Cushioning (Revised)
---

# Gift-Packing Skill for Store Profile with Courier Cushioning (Revised)

## Purpose
Pack gift items according to order attributes, with explicit delegation of courier cushioning to a shared atomic skill.

## When to Use
When processing gift boxes for store profiles where:
- `birthday: true` (requires item c)
- `gift_wrap: true` (requires item e)
- `first_order: true` (may include items b, a, d)
- `courier: true` (triggers [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: adds item f])

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `first_order`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon)

## Workflow
1. **Check order attributes**:
   - If `birthday: true`, pack item c (Birthday card).
   - If `gift_wrap: true`, pack item e (Decorative ribbon).
   - If `first_order: true`, consider packing items b (Cookies), a (Tea), and d (Tasting sample).
2. **Handle courier delivery**:
   - If `courier: true`, [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: adds item f].
3. **Seal the box** only when all required items are packed (no extras).

## Verification
- Confirm item c is present when `birthday: true`.
- Confirm item e is present when `gift_wrap: true`.
- Confirm item f is added via reuse reference when `courier: true`.
- Ensure no extra items are packed beyond required conditions.

## Constraints / Guardrails
- This skill does not handle item x (Brand sticker) or y (Coaster).
- Items b, a, and d are conditionally included based on `first_order: true` but lack definitive attribute correlations.
- The reuse reference for item f is only active when `courier: true`.

## Output
- A gift box containing:
  - Item c (if `birthday: true`)
  - Item e (if `gift_wrap: true`)
  - Items b, a, d (if `first_order: true`)
  - Item f (via reuse reference if `courier: true`)
- No extraneous items.
