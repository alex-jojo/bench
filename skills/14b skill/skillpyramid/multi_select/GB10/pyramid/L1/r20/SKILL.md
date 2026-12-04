---
name: multi-select-gb10-r20
description: |
  Provisional Skill for Gift Packing with Conditional Reuse
---

# Provisional Skill for Gift Packing with Conditional Reuse

## Purpose
Pack items `a` (Tea) and `b` (Cookies) when `first_order` is true, using a shared atomic skill for conditional packing of `c` (Birthday card) and `f` (Extra cushioning pad).

## When to Use
- When `first_order` is true (requires `a` and `b`)
- When `birthday` is true (requires `c` via reused skill)
- When `courier` is true (requires `f` via reused skill)

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `birthday` (boolean), `courier` (boolean)

## Workflow
1. Pack one unit of `a` (Tea) and `b` (Cookies) when `first_order` is true.
2. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier conditions | provides: conditional packing of `c` and `f`]
3. Seal the box only when exactly one unit of `a` and `b` is present (if `first_order` is true), and any additional items (`c` or `f`) as determined by the reused skill.

## Verification
- Confirm presence of `a` and `b` in the box when `first_order` is true
- Confirm presence of `c` in the box when `birthday` is true (via reused skill)
- Confirm presence of `f` in the box when `courier` is true (via reused skill)
- Ensure no other items (`x`, `y`, `d`, `e`) are present in the box

## Constraints / Guardrails
- Only applies to items `a`, `b`, `c`, and `f`
- Does not handle other packing rules or attributes
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `a` (if `first_order` is true)
- Exactly one unit of `b` (if `first_order` is true)
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- No other items in the box
