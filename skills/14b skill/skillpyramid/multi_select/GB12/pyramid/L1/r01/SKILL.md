---
name: multi-select-gb12-r01
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

# Provisional Skill for Gift Box Packing with Birthday Card Delegation

## Purpose  
Pack gift box items based on courier delivery requirements while delegating birthday card inclusion to a shared atomic skill.

## When to Use  
When processing orders with `courier: true`, `member: true`, `gift_wrap: false`, `birthday: false`, and `first_order: false`.

## Inputs / Expected Context  
- Order slip with attributes: `courier: true`, `member: true`, `gift_wrap: false`, `birthday: false`, `first_order: false`  
- Shelf items: `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), `c` (Birthday card)  
- Access to the `check-birthday-include-c` skill for conditional card inclusion  

## Workflow  
1. Pack one unit each of `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad).  
2. [reuse skill: check-birthday-include-c | when: birthday is true | provides: include item `c` (Birthday card) if needed]  
3. Do not pack `d` (Tasting sample), `y` (Coaster), or any other items.  

## Verification  
- Confirm presence of `a`, `b`, and `f` in the box.  
- Verify that `c` is present **only when** `birthday: true` (via reuse skill).  
- Ensure no extraneous items like `d` or `y` are included.  

## Constraints / Guardrails  
- Only applies to orders with `courier: true` and `member: true`.  
- Does not handle `gift_wrap`, `first_order`, or other attributes.  
- Relies on `check-birthday-include-c` for birthday-specific logic.  

## Output  
- A sealed box containing exactly one unit each of `a`, `b`, and `f`.  
- Optional inclusion of `c` (Birthday card) if `birthday: true` (via reuse skill).
