---
name: multi-select-gb02-r16
description: |
  Provisional Skill for Gift Box Packing with Reused Decorative and Cushioning Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items for profile-30 using shared logic for decorative ribbon and cushioning pad, and profile-specific rules for tea, cookies, and birthday card exclusions.

## When to Use
- When processing order profiles with `member` and `first_order` true
- When `gift_wrap` is true (requires decorative ribbon e)
- When `birthday` is false (excludes birthday card c)

## Inputs / Expected Context
- Current order slip with `gift_wrap`, `courier`, `birthday`, `member`, `first_order` attributes
- Access to shelf items a (tea), b (cookies), c (birthday card), e (decorative ribbon), f (cushioning pad)

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap and courier attributes | provides: pack e if gift_wrap is true, f if courier is true]
2. Pack **`a`** (Tea) and **`b`** (Cookies) if the customer is a **first-time member** (`member` and `first_order` true).  
3. **Do not** include **`c`** (Birthday card) if `birthday` is false.  
4. **Do not** include **`d`** (Tasting sample), **`x`** (Brand sticker), or **`y`** (Coaster) unless explicitly required by other attributes (not confirmed here).  

## Verification
- Confirm that e is present in the box when `gift_wrap` is true (via shared logic)
- Confirm that f is present in the box only if `courier` is true (via shared logic)
- Confirm that a and b are packed when `member` and `first_order` are true
- Ensure c is excluded when `birthday` is false
- Ensure no other items (d, x, y) are included

## Constraints / Guardrails
- Only applies to items a, b, c, e, f
- Does not handle other packing rules or attributes
- Must be used as a component of broader packing policies
- `courier` attribute must be explicitly true to include f

## Output
- Exactly one unit of e if `gift_wrap` is true
- Exactly one unit of f if `courier` is true
- Exactly one unit of a and b if `member` and `first_order` are true
- No unit of c if `birthday` is false
- No other items in the box
