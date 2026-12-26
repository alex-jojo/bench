---
name: multi-select-gb08-r20
description: |
  Provisional Gift-Packing Skill (Profile-22) with reusable cushioning logic
---

# Provisional Gift-Packing Skill (Profile-22)

## Purpose
Pack gift items for first-time members and include courier-specific cushioning via reuse

## When to Use
Triggered for orders where `first_order` and `member` are both true, and optionally when `courier` is true

## Inputs / Expected Context
- Order slip with `first_order`: true and `member`: true
- Shelf items `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad)
- Access to reusable skill `include-extra-cushioning-pad-for-courier`

## Workflow
1. Pack one unit each of `a` (Tea) and `b` (Cookies) if `first_order` and `member` are both true  
2. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]  
3. Seal the box after packing the required items  

## Verification
- Confirm the box contains exactly one unit of `a` and `b` when `first_order` and `member` are true  
- Ensure item `f` is included when `courier` is true (via reuse verification)  
- Ensure no extra units of `a`, `b`, or `f` are added when conditions are false  

## Constraints / Guardrails
- Only applies to first-time members (`first_order`: true, `member`: true)  
- Courier cushioning logic is delegated to `include-extra-cushioning-pad-for-courier`  
- Does not consider `birthday`, `gift_wrap`, or other attributes  

## Output
A gift box containing `a` (Tea), `b` (Cookies), and optionally `f` (Extra cushioning pad) based on order attributes, sealed per policy
