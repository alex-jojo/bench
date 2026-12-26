---
name: multi-select-gb06-r10
description: |
  Provisional Skill for Gift Box Packing with conditional item inclusion delegation
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes with conditional item inclusion based on order attributes, delegating first-time customer item inclusion to a lower-level skill.

## When to Use
When processing gift box packing tasks with known order attributes (birthday, member, first_order, etc.)

## Inputs / Expected Context
- Order slip with attributes (birthday, member, first_order, gift_wrap, courier)
- Access to shelf items a, b, c, d, e, f, x, y

## Workflow
1. Check order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
2. If `birthday` is **true**, **include** item `c` ("Birthday card")
3. If `first_order` is **true**, [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
4. Do **not** include items `a`, `b`, or `e` in this profile (birthday=true, first_order=false)
5. Seal the box only when it contains **exactly** the required items (e.g., `c` for birthday=true case)

## Verification
- Confirm item `c` is included when `birthday`=true
- Confirm reuse of `conditional-first-order-items` when `first_order`=true
- Verify box contains no extraneous items in all cases

## Constraints / Guardrails
- Only applies to birthday=true profile when explicitly testing this scenario
- Delegates first_order=true item inclusion to `conditional-first-order-items` skill
- Does not handle exclusion rules for other items outside this profile

## Output
A gift box containing:
- Item `c` (Birthday card) when `birthday`=true
- Items `a`, `b`, `d` when `first_order`=true (via reuse)
- No other items in this specific test profile
