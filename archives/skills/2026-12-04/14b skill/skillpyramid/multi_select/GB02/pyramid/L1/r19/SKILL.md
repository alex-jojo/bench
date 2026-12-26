---
name: multi-select-gb02-r19
description: |
  Provisional Skill for Gift Box Packing with Reused Decorative Ribbon/Cushioning Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on order attributes, reusing standardized ribbon/cushioning logic.

## When to Use
- When processing gift box orders with known attributes (birthday, gift_wrap, courier, etc.)
- When needing to ensure decorative ribbon (e) and cushioning pad (f) are conditionally included

## Inputs / Expected Context
- Current order slip with attributes: birthday, gift_wrap, courier
- Shelf access to items c (Birthday card), a (Tea), b (Cookies)
- Reuse of [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes present | provides: conditional e/f packing]

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes present | provides: conditional e/f packing]
2. Check `birthday`: If true, include **c (Birthday card)**
3. Avoid adding unneeded items (e.g., `f` in R19 earned 0 reward, suggesting it was unnecessary when not required by courier)
4. Seal only when all required items are present and no extras

## Verification
- Confirm **c (Birthday card)** is present when `birthday: true`
- Trust reuse skill to verify e/f inclusion based on gift_wrap/courier
- Ensure no unneeded items are included (e.g., avoid adding `f` unless required by courier)

## Constraints / Guardrails
- **c (Birthday card)** is required for `birthday: true` but may have exceptions
- Reuse skill only handles e/f packing - does not affect other item rules
- Must validate other items (like c) separately after reuse call
- Avoid adding items without clear requirements (e.g., d, x, y)

## Output
- **c (Birthday card)** when `birthday: true`
- Exactly one unit of e (if gift_wrap: true) and/or f (if courier: true) via reuse
- No other items unless explicitly required by other attributes
