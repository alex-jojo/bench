---
name: multi-select-gb07-r10
description: |
  Provisional Gift-Packing Skill with Reused Conditional Logic
---

# Provisional Gift-Packing Skill with Reused Conditional Logic

## Purpose
Pack items a (Tea) and b (Cookies) when `first_order` is true, and delegate conditional packing of c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) to a shared atomic skill based on `birthday`, `gift_wrap`, and `courier` attributes.

## When to Use
When processing an order with `first_order` = true (requires a and b) and/or conditional attributes (birthday, gift_wrap, courier) that may require c, e, or f.

## Inputs / Expected Context
Order slip with attributes: `first_order` (bool), `birthday` (bool), `gift_wrap` (bool), `courier` (bool)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.  
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]  
3. **Do not pack d (Tasting sample)** unless additional evidence supports its inclusion (not confirmed here).  
4. Seal the box only when it contains exactly one unit of each required item (a, b, and any conditionally packed items from the shared skill) and no others.  

## Verification
- Items **a** and **b** are present only when `first_order` is true.  
- Items **c**, **e**, and **f** are handled by the `conditional-item-pack` skill (ensuring they appear only when their respective attributes are true).  
- Item **d** is excluded unless explicitly required by verified conditions.  

## Constraints / Guardrails
- Do not pack items **d, x, y** or extra copies of **a, b, c, e, f**.  
- Only one unit of each required item is allowed.  
- The `conditional-item-pack` skill must be used exclusively for c, e, f logic.  

## Output
A box containing exactly one unit of **a** and **b** (if `first_order` is true) plus any items **c, e, or f** conditionally packed via the `conditional-item-pack` skill, with no extraneous items.
