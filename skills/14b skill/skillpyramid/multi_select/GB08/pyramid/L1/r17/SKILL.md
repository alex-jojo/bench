---
name: multi-select-gb08-r17
description: |
  Provisional Gift-Packing Skill with Reused Courier Cushioning
---

# Provisional Gift-Packing Skill with Reused Courier Cushioning

## Purpose
Pack gift items based on gift_wrap status while reusing standardized courier cushioning logic

## When to Use
Triggered when gift_wrap is true and courier delivery is requested

## Inputs / Expected Context
- Observation of `gift_wrap: true` and `courier: true` attributes
- Access to shelf items e (Decorative ribbon), a (Tea), b (Cookies)
- Availability of [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]

## Workflow
1. Pack "e" (Decorative ribbon) if `gift_wrap` is true  
2. Pack "a" (Tea) and "b" (Cookies) if `gift_wrap` is true (tentative, based on R17)  
3. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]  
4. Seal the box after packing required items  

## Verification
- Confirm box contains "e", "a", and "b" when `gift_wrap: true`  
- Verify exactly one unit of item f is present when `courier: true`  
- Ensure no extra items are added beyond required set  

## Constraints / Guardrails
- Only applies to gift-wrap and courier-related scenarios as per original rules  
- Does not handle courier delivery logic directly (delegated to reused skill)  
- No assumptions about `birthday`, `first_order`, or `member` attributes  

## Output
A gift box containing decorative ribbon, tea, cookies, and extra cushioning pad (when applicable) for courier delivery under gift-wrap conditions
