---
name: multi-select-gb02-r14
description: |
  Gift Box Packing Rules (Trajectory R14) with shared tea/cookies packing
---

# Gift Box Packing Rules (Trajectory R14)

## Purpose
Packs gift items based on order attributes, using a shared base operation for Tea and Cookies.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes with conditional additions

## Inputs / Expected Context
- Order attributes: birthday, member, first_order, gift_wrap, courier
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), f (Extra cushioning pad), e (Decorative ribbon), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: Tea and Cookies]
2. Pack items based on the following order:  
   - `c` (Birthday card) if `birthday` is true.  
   - `f` (Extra cushioning pad) if `courier` is true.  
   - `d` (Tasting sample) if `member` is true.  
   - Skip `e`, `x`, and `y` unless further evidence confirms their conditions.  

3. **Seal** the box only after confirming it contains exactly the required items (no extra units, no missing required items).  

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Verify conditional items (c, f, d) are present when their attributes are true
- Ensure no extra units or missing required items

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- Requires the always-pack-tea-and-cookies skill to be available

## Output
- Box with exactly one unit of "a" (Tea) and "b" (Cookies), plus conditional items based on order attributes
