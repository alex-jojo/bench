---
name: multi-select-gb12-r17
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

# Provisional Skill for Gift Box Packing

## Purpose  
Pack a gift box according to observed item inclusion rules, delegating birthday-specific logic to a shared skill.

## When to Use  
When processing an order with known attributes (`birthday`, `gift_wrap`, etc.) and shelf access for items `a`–`y`.

## Inputs / Expected Context  
- Order slip with attributes: `birthday`, `gift_wrap`, `member`, `first_order`, `courier`  
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)  

## Workflow  
1. [reuse skill: check-birthday-include-c | when: `birthday: true` | provides: "Add item `c` (Birthday card) to box"]  
2. Include `e` (Decorative ribbon) if `gift_wrap: true` (observed in R17).  
3. Verify other items (`a`, `b`, `d`, etc.) based on additional attributes or policies not observed here.  
4. Seal the box with `seal()` only when all required items are present **once** and no extras.  

## Verification  
- Confirm item `c` is present **only when** `birthday: true` (via delegated skill).  
- Ensure `e` is included if `gift_wrap: true`.  
- Validate no unneeded items (`x`, `y`, `f`) are added without explicit rules.  

## Constraints / Guardrails  
- Delegated birthday logic applies **only** to item `c`.  
- Does not handle `gift_wrap`, `courier`, or other attributes directly.  
- Unclear conditions for `d` (Tasting sample), `a` (Tea), and `b` (Cookies) remain provisional.  

## Output  
- A gift box containing:  
  - `c` (Birthday card) if `birthday: true`  
  - `e` (Decorative ribbon) if `gift_wrap: true`  
  - Other items (`a`, `b`, `d`) based on unverified rules or defaults  
- Sealed only when all required items are present once and no extras
