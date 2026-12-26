---
name: multi-select-gb02-r18
description: |
  Gift Box Packing Skill (Profile-17) with reusable ribbon/cushioning logic
---

# Gift Box Packing Skill (Profile-17)

## Purpose
Pack birthday cards, tea, and cookies with conditional ribbon/cushioning via reusable logic

## When to Use
- When handling orders with birthday: true (requires item c)
- For non-member, non-first-order customers (requires items a and b)
- When gift_wrap or courier attributes are present (delegates to shared packing logic)

## Inputs / Expected Context
- Current order slip with birthday, gift_wrap, courier, member, and first_order attributes
- Access to shelf items a (Tea), b (Cookies), c (Birthday card)
- Access to shared skill pack-decorative-ribbon-and-cushioning-pad

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are present | provides: conditional packing of e and f]
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Pack `a` (Tea) and `b` (Cookies) unconditionally.  
4. Seal the box only when exactly one unit of required items is present and no extras.  

## Verification
- Confirm `c` is present when `birthday` is true
- Confirm `a` and `b` are always included
- Verify shared skill correctly handles e (when gift_wrap) and f (when courier)
- Ensure no extra items are present in the final box

## Constraints / Guardrails
- Only applies to items a, b, c (other items handled by shared skill)
- Requires explicit sealing after all required items are packed
- Does not handle edge cases for gift_wrap/courier conflicts

## Output
- Exactly one unit of `c` if `birthday` is true
- Exactly one unit each of `a` and `b` unconditionally
- Decorative ribbon (e) and cushioning pad (f) as determined by shared logic
- Sealed box with no extra items
