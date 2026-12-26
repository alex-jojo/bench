---
name: multi-select-gb12-r11
description: |
  Gift-Packing Skill for Profile-15 with Birthday Card Delegation
---

# Gift-Packing Skill for Profile-15 with Birthday Card Delegation

## Purpose
Pack a gift box for Profile-15 orders, delegating birthday card inclusion to a dedicated skill and conditionally adding ribbon/coaster for gift wrapping.

## When to Use
When processing orders for Profile-15 that may involve birthday attributes, gift wrapping, or other contextual requirements.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`
- Shelf items: `c` (Birthday card), `e` (Ribbon), `y` (Coaster), `a` (Tea), `b` (Cookies), `d` (Tasting sample)

## Workflow
1. [reuse skill: check-birthday-include-c | when: birthday is true | provides: pack item c]  
2. If `gift_wrap` is true, pack `e` (Decorative ribbon) and `y` (Coaster)  
3. Evaluate `first_order`/`member` attributes to determine inclusion of `a` (Tea) and `b` (Cookies)  
4. Avoid packing `d` (Tasting sample) unless explicitly required by order context  
5. Seal box only when all required items are present and no extras  

## Verification
- Confirm item `c` is in the box **only when** `birthday: true`  
- Ensure `e` and `y` are included **only when** `gift_wrap: true`  
- Validate that `a`/`b` are included based on `first_order`/`member` logic  
- Confirm no extraneous items like `d` are packed  

## Constraints / Guardrails
- Must use [reuse skill: check-birthday-include-c] for birthday card logic  
- Cannot assume `first_order`/`member` rules without explicit order context  
- Must not include `d` unless explicitly required by order attributes  
- Must seal only when all required items are present  

## Output
A gift box containing:
- `c` (Birthday card) if `birthday: true`
- `e` and `y` if `gift_wrap: true`
- `a`/`b` based on `first_order`/`member` logic
- No extraneous items like `d` or unneeded additions
