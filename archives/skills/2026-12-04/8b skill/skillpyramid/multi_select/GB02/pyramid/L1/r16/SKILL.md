---
name: multi-select-gb02-r16
description: |
  Gift Box Packing Rules Based on Order Attributes with Shared Tea/Cookies Logic
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Packs gift box items according to order attributes, reusing shared tea and cookies logic

## When to Use
- When handling gift wrapping, first_order, or other order attributes
- As part of the base packing workflow for all gift boxes

## Inputs / Expected Context
- Order attributes: birthday, member, first_order, gift_wrap, courier
- Shelf items: a (Tea), b (Cookies), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base packing required | provides: tea and cookies]
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true
3. Avoid packing `f` (Extra cushioning pad) unless additional constraints apply
4. Seal only when the box contains exactly the required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from shared skill
- Verify `e` is present when `gift_wrap` is true
- Ensure no extra items beyond required components

## Constraints / Guardrails
- Must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- Shared tea/cookies logic must be applied first

## Output
- Box with base items (tea, cookies) plus conditional additions (ribbon, cushioning)
