---
name: multi-select-gb02-r10
description: |
  Skill: Gift Box Packing for Profile-21 with reusable cushioning logic
---

# Gift Box Packing for Profile-21

## Purpose
Pack tea (a), cookies (b), and birthday card (c) based on first_order and birthday attributes, with reusable logic for courier cushioning (f).

## When to Use
- When first_order = true (requires tea and cookies)
- When birthday = true (requires birthday card)
- When courier = true (requires cushioning pad via shared logic)

## Inputs / Expected Context
- Current order slip with first_order, birthday, and courier attributes
- Access to shelf items a (Tea), b (Cookies), c (Birthday card)
- Access to shared skill `pack-decorative-ribbon-and-cushioning-pad`

## Workflow
1. Pack one unit of `a` (Tea) and `b` (Cookies) for first_order = true.  
2. Pack one unit of `c` (Birthday card) if `birthday` = true.  
3. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: courier = true | provides: cushioning pad (f)]  
4. Seal the box when all required items are included and no extras.  

## Verification
- Confirm that `a` and `b` are present when first_order = true  
- Confirm that `c` is present when birthday = true  
- Confirm that `f` is present when courier = true (via shared skill)  
- Ensure no other items are included  

## Constraints / Guardrails
- Only applies to items a, b, c, and f  
- Does not handle gift_wrap attribute or decorative ribbon (e)  
- Relies on shared skill for courier cushioning logic  
- Must be used as a component of broader packing policies  

## Output
- Exactly one unit of `a` and `b` if first_order = true  
- Exactly one unit of `c` if birthday = true  
- Exactly one unit of `f` if courier = true (via shared skill)  
- No other items in the box
