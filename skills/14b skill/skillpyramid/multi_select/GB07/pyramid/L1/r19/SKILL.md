---
name: multi-select-gb07-r19
description: |
  Provisional Skill for Gift Box Packing with Reused Conditional Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack confirmed items a (Tea) and b (Cookies) while delegating conditional item packing (c, e, f) to a shared skill based on order attributes.

## When to Use
When handling gift box packing for orders with attributes: birthday (bool), gift_wrap (bool), courier (bool), member (bool), first_order (bool)

## Inputs / Expected Context
Order slip with attributes: birthday, gift_wrap, courier, member, first_order
Confirmed inclusions from R19 episode: items a (Tea) and b (Cookies)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Pack **`a` (Tea)** and **`b` (Cookies)** first (both earned rewards in R19).
3. Avoid packing **`c` (Birthday card)** if `birthday: false` (untested but logically consistent).
4. Do not assume `gift_wrap: false` excludes **`e` (Decorative ribbon)** or **`f` (Extra cushioning pad)**—this episode’s failure suggests ambiguity.
5. **`d` (Tasting sample)**, **`y` (Coaster)**: No evidence confirms their necessity. Their inclusion in this failed attempt suggests they may be optional or context-dependent.

## Verification
- Item c is present only when birthday is true (delegated to conditional-item-pack).
- Item e is present only when gift_wrap is true (delegated to conditional-item-pack).
- Item f is present only when courier is true (delegated to conditional-item-pack).
- Items a and b must be present (confirmed in R19).
- Items d, y must not be present unless explicitly required by other rules (unconfirmed).

## Constraints / Guardrails
- Do not pack items d, y, x, or extra copies of a, b, c, e, f.
- Only one unit of each required item is allowed.
- Avoid assuming conditional rules for e/f when gift_wrap/courier are false.

## Output
A box containing:
- Exactly one unit of `a` (Tea)
- Exactly one unit of `b` (Cookies)
- Zero or one units of `c`, `e`, or `f` based on order attributes
- No other items (d, y, x, etc.) unless explicitly required by other rules
