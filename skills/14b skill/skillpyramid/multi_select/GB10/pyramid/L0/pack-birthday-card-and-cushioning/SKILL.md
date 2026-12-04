---
name: pack-birthday-card-and-cushioning
description: |
  Atomic skill for conditional packing of birthday card and cushioning pad
---

# Pack Birthday Card and Cushioning Pad

## Purpose
Pack item `c` (Birthday card) when `birthday` is true, and item `f` (Extra cushioning pad) when `courier` is true based on order attributes.

## When to Use
- When `birthday` is true (requires `c`)
- When `courier` is true (requires `f`)

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean)

## Workflow
1. Check if `birthday` is true. If yes, pack item `c` (Birthday card) exactly once.
2. Check if `courier` is true. If yes, pack item `f` (Extra cushioning pad) exactly once.
3. Do not pack any other items.

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `c` and `f`
- Does not handle other packing rules or attributes
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- No other items in the box
