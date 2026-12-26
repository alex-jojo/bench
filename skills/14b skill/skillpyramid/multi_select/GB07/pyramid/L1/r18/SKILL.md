---
name: multi-select-gb07-r18
description: |
  Gift-Packing Skill (Provisional) with conditional item reuse
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack items a (Tea) and b (Cookies) based on `first_order` and `member` attributes, and conditionally include c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) via reused logic.

## When to Use
When order attributes include combinations of `first_order`, `member`, `birthday`, `gift_wrap`, or `courier` that require specific item inclusions.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool), first_order (bool), member (bool)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** when `first_order = true` and `member = true` (untested conditions).  
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]  
3. Seal the box after packing exactly one unit of each required item.

## Verification
- **a (Tea)** and **b (Cookies)** are present only when `first_order = true` and `member = true`.  
- **c (Birthday card)** is present only when `birthday = true`.  
- **e (Decorative ribbon)** is present only when `gift_wrap = true`.  
- **f (Extra cushioning pad)** is present only when `courier = true`.

## Constraints / Guardrails
- Do not pack items d, x, y, or extra copies of a, b, c, e, f.  
- Only one unit of each required item is allowed.  
- Ensure the reused conditional-item-pack does not conflict with first_order/member-based packing of a and b.

## Output
A box containing exactly one unit of each item (a, b, c, e, or f) that matches the true attributes of the order.
