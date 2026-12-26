---
name: multi-select-gb02-r15
description: |
  Gift Box Packing Skill (Provisional) with reusable tea and cookies inclusion
---

# Gift Box Packing Skill (Provisional)

## Purpose
Packs a gift box by reusing the shared base operation for Tea and Cookies, then conditionally adding other items based on order attributes.

## When to Use
- When packing gift boxes with conditional requirements for Birthday card, Tasting sample, Decorative ribbon, Extra cushioning pad, Brand sticker, and Coaster
- After executing the shared base operation for Tea and Cookies

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `gift_wrap`, `courier`, `member`
- Shelf items: Tea (a), Cookies (b), Birthday card (c), Tasting sample (d), Decorative ribbon (e), Extra cushioning pad (f), Brand sticker (x), Coaster (y)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: | provides: adds Tea and Cookies]
2. **Pack items** based on the order attributes:  
   - Include `c` only if `birthday` is true.  
   - Include `d` only if `first_order` is true.  
   - Include `e`, `x`, and `y` only if `gift_wrap` is true.  
   - Include `f` only if `courier` is true.  
3. **Seal** the box **only** when the box contains exactly the required items (no extra units or items).  
4. **Avoid** packing unneeded items (e.g., `c`, `d`, `e`, `x`, `y`, `f` in R15 when their conditions (e.g., `birthday`, `first_order`, `gift_wrap`, `courier`) are false).

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Verify conditional items are added only when their respective attributes are true
- Ensure no extra units or unneeded items are present

## Constraints / Guardrails
- This skill must follow the shared base operation for Tea and Cookies
- Cannot be used without first executing the shared skill
- Must respect the 12-call limit including all packing and sealing actions
- Cannot directly reference the shared skill's implementation

## Output
- Sealed box with Tea (a), Cookies (b), and conditionally added items based on order attributes
