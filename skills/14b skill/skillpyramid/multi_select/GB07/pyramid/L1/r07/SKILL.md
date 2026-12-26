---
name: multi-select-gb07-r07
description: |
  Gift-Packing Skill for Profile-25 with conditional item reuse
---

# Gift-Packing Skill for Profile-25

## Purpose
Pack default items a (Tea) and b (Cookies), delegating conditional item packing (c, e, f) to the `conditional-item-pack` skill based on order attributes.

## When to Use
When fulfilling gift boxes for Profile-25 with observed order attributes (birthday, gift_wrap, courier).

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Pack **a (Tea)** and **b (Cookies)** (assumed required by default).  
3. Seal the box only when all required items are included.  

## Verification
- Items c, e, and f are present only when their respective attributes (birthday, gift_wrap, courier) are true (managed by `conditional-item-pack`).
- Items a and b are always included unless explicitly excluded by order constraints.
- No unneeded items (d, x, y) are present.

## Constraints / Guardrails
- Do not pack items d (Tasting sample), x (Brand sticker), or y (Coaster).
- Only one unit of each required item is allowed.
- Respect `conditional-item-pack`'s constraints for items c, e, f.

## Output
A box containing:
- Always: **a (Tea)** and **b (Cookies)**
- Conditionally: **c (Birthday card)** (if birthday: true), **e (Decorative ribbon)** (if gift_wrap: true), **f (Extra cushioning pad)** (if courier: true)
