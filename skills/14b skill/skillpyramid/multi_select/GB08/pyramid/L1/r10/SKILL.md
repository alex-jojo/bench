---
name: multi-select-gb08-r10
description: |
  Provisional Skill for Gift Box Packing with Reused Cushioning Logic
---

# Provisional Skill for Gift Box Packing with Reused Cushioning Logic

## Purpose
Pack a gift box according to order attributes, delegating courier-specific cushioning to a shared atomic skill.

## When to Use
Triggered by any gift box packing task requiring evaluation of order attributes (birthday, courier, etc.).

## Inputs / Expected Context
- Order slip with attributes: birthday, courier, first_order, gift_wrap, member
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Check `birthday`: If true, pack `c` (Birthday card).  
2. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f for courier delivery]  
3. Pack `a` (Tea) and `b` (Cookies) unless evidence contradicts.  
4. Avoid packing `d` (Tasting sample) unless required by untested conditions.  
5. Seal only when all required items are present (per rules above).  

## Verification
- Confirm the box contains exactly one unit of item f when courier: true (via reuse skill)
- Ensure no extra units of item f are added when courier: false
- Validate presence of `c` when `birthday` is true
- Confirm `a` and `b` are packed unless contradicted by evidence

## Constraints / Guardrails
- Only applies to gift box packing tasks
- Does not consider untested attributes for items `e`, `x`, `y`
- Cannot be used independently of order attribute checks

## Output
A gift box containing required items based on order attributes, with item f added via reuse skill when courier delivery is requested.
