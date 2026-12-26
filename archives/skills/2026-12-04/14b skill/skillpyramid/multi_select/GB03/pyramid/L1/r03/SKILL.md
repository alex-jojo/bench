---
name: multi-select-gb03-r03
description: |
  Provisional Gift-Packing Skill (Profile-09) with delegated birthday/gift-wrap logic
---

# Provisional Gift-Packing Skill (Profile-09)

## Purpose
Pack tea (a) and cookies (b) while delegating conditional inclusion of birthday card (c) and ribbon (e) to shared logic.

## When to Use
Triggered by order attributes requiring birthday card (c) or decorative ribbon (e) inclusion, plus observed need for tea (a) and cookies (b).

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean)
- Shelf availability of items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)
- Historical observation R03: successful outcome with ["e", "b", "a", "c"]

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday or gift_wrap attributes present | provides: conditional inclusion of `c` and `e`]
2. Pack **`a`** (Tea) and **`b`** (Cookies) as observed in this profile.
3. Seal the box when all required items are included.

## Verification
- Confirm reuse of conditional-inclusion-birthday-ribbon for `c`/`e` handling
- Verify presence of `a` (Tea) and `b` (Cookies) in final box
- Ensure no extraneous items beyond `a`, `b`, `c`, and `e` are included

## Constraints / Guardrails
- Only applies to items a, b, c, and e
- Does not handle other items or attributes (e.g., `first_order`, `courier`)
- Assumes shelf availability of required items

## Output
Box containing:
- `a` (Tea) and `b` (Cookies) always
- `c` (Birthday card) if `birthday: true`
- `e` (Decorative ribbon) if `gift_wrap: true`
