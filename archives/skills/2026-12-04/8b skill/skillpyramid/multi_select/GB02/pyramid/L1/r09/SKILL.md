---
name: multi-select-gb02-r09
description: |
  Gift Box Packing Rules Based on Order Attributes with Tea and Cookies Always Included
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Packs gift box items based on order attributes while always including Tea (a) and Cookies (b) through a reusable operation.

## When to Use
- When gift wrapping, birthday, or courier delivery is required
- As part of gift box preparation with conditional item additions

## Inputs / Expected Context
- Order attributes: birthday, gift_wrap, courier
- Shelf items: e (Decorative ribbon), c (Birthday card), f (Extra cushioning pad)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | provides: Tea and Cookies]
2. Pack items based on conditions:  
   - `e` if `gift_wrap` is true  
   - `c` if `birthday` is true  
   - `f` if `courier` is true  
3. Seal box only when it contains exactly the required items (no extra or missing items)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Verify conditional items (`e`, `c`, `f`) are present based on their respective attributes
- Ensure no other items are included from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit

## Output
- Box with Tea (a), Cookies (b), and conditional items (`e`, `c`, `f`) based on attributes
