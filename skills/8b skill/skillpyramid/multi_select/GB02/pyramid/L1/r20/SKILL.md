---
name: multi-select-gb02-r20
description: |
  Gift Box Packing Rules for Profile with `gift_wrap: true` and `birthday: true`, using shared tea and cookies packing
---

# Gift Box Packing Rules for Profile with `gift_wrap: true` and `birthday: true`

## Purpose
Packs gift box items for profiles with `gift_wrap: true` and `birthday: true`, leveraging shared tea and cookies packing.

## When to Use
- When `gift_wrap` is true and `birthday` is true
- As part of gift box preparation for celebratory orders

## Inputs / Expected Context
- `gift_wrap: true` and `birthday: true` order attributes
- Available shelf items: a (Tea), b (Cookies), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: gift wrapping is required | provides: tea and cookies]
2. Pack `e` (Decorative ribbon) and `f` (Extra cushioning pad) if `gift_wrap` is true
3. Seal the box after confirming all required items are included (no extra or missing items)

## Verification
- Confirm box contains exactly one unit of "a" (Tea), "b" (Cookies), "e" (Decorative ribbon), and "f" (Extra cushioning pad)
- No other items should be present from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit

## Output
- Box with exactly one unit of "a" (Tea), "b" (Cookies), "e" (Decorative ribbon), and "f" (Extra cushioning pad)
