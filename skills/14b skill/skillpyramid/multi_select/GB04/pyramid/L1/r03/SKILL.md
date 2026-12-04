---
name: multi-select-gb04-r03
description: |
  Gift-Packing Skill for Profile-03
---

# Gift-Packing Skill for Profile-03

## Purpose
Pack gift boxes for Profile-03 customers according to attribute-based inclusion rules, with special handling for birthday cards.

## When to Use
This skill is triggered for orders with Profile-03 customer attributes, including specific combinations of `birthday`, `first_order`, `gift_wrap`, `member`, and `courier` flags.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `first_order`, `gift_wrap`, `member`, `courier`
- Shelf inventory with items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- Task status: open box, remaining calls, and session tracking

## Workflow
1. Pack **`a`** and **`b`** first (always required).  
2. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: include item `c` (Birthday card)]  
3. Skip **`d`**, **`e`**, and **`f`** unless their respective attributes (`first_order`, `gift_wrap`, `courier`) are **true**.  
4. Add **`y`** if `member` is **true** (tentative, unresolved).  
5. Seal the box **only** when all required items are included and no extraneous items (e.g., `f` in R03).  

## Verification
- Confirm that the gift box contains:
  - `a` and `b` always
  - `c` when `birthday` is true (verified via reuse skill)
  - `d` when `first_order` is true
  - `e` when `gift_wrap` is true
  - `y` when `member` is true (tentative)
- Confirm no inclusion of `f` (Extra cushioning pad) unless explicitly required (no evidence of condition)
- Confirm no extraneous items in the final sealed box

## Constraints / Guardrails
- Only applicable when order attributes are explicitly defined (true/false)
- Does not handle item availability or shelf stock checks
- `y` (Coaster) inclusion remains unresolved due to conflicting evidence
- `f` (Extra cushioning pad) is never required based on successful case analysis

## Output
- A sealed gift box containing:
  - `a` (Tea)
  - `b` (Cookies)
  - `c` (Birthday card) if `birthday` is true
  - `d` (Tasting sample) if `first_order` is true
  - `e` (Decorative ribbon) if `gift_wrap` is true
  - `y` (Coaster) if `member` is true (tentative)
- No extraneous items in the box
