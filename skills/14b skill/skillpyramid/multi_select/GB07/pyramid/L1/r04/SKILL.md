---
name: multi-select-gb07-r04
description: |
  Gift-Packing Skill (Profile-02) with conditional item delegation
---

# Gift-Packing Skill (Profile-02)

## Purpose
Pack items a, b, and d (Tea, Cookies, Tasting sample) as observed, and delegate conditional packing of items c, e, and f (Birthday card, Decorative ribbon, Extra cushioning pad) to the shared conditional-item-pack skill.

## When to Use
When packing gifts for orders with unspecified conditions, relying on observed patterns and delegated conditional logic.

## Inputs / Expected Context
- Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)
- Shelf items a, b, d already present in the box from prior steps

## Workflow
1. Pack items `a`, `b`, and `d` (Tea, Cookies, Tasting sample) as observed in this episode.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Seal the box after packing exactly one unit of each required item (a, b, d plus any conditionally added c, e, f).

## Verification
- Items a, b, d are present as observed in this episode.
- Items c, e, f are present only when their respective order attributes (birthday, gift_wrap, courier) are true, as enforced by the reused conditional-item-pack skill.

## Constraints / Guardrails
- Do not pack items x, y, or extra copies of a, b, d, c, e, f.
- Only one unit of each required item is allowed.
- The conditional-item-pack skill must be used for c, e, f logic.

## Output
A box containing exactly one unit of items a, b, d (as observed) and any conditionally included items c, e, or f based on order attributes.
