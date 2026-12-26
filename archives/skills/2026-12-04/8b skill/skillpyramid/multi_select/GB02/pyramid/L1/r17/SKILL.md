---
name: multi-select-gb02-r17
description: |
  Gift Box Packing Rules Based on Order Attributes with Shared Tea/Cookies
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Packs gift items based on order attributes, using a shared skill for unconditional Tea and Cookies inclusion.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes with conditional additions

## Inputs / Expected Context
- Order attributes: birthday, first_order, gift_wrap, courier
- Shelf items: a (Tea), b (Cookies), e (Ribbon), f (Cushioning), c (Birthday card)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: Tea and Cookies]
2. If `gift_wrap` is true, include **e** (Decorative ribbon) and **f** (Extra cushioning pad)
3. If `birthday` is true, include **c** (Birthday card)
4. Seal the box after confirming required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from shared skill
- Verify conditional items (e, f, c) are present based on attributes
- No other items should be present from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- Shared skill handles base requirements; this skill manages conditional additions

## Output
- Box with mandatory Tea (a) and Cookies (b) from shared skill
- Conditional items (e, f, c) added based on order attributes
