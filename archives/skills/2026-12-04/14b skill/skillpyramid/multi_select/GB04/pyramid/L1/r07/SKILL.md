---
name: multi-select-gb04-r07
description: |
  Gift-Packing Skill (Profile-01) with birthday-card delegation
---

# Gift-Packing Skill (Profile-01)

## Purpose
Pack a gift box with Tea (a) and Cookies (b), and delegate Birthday card (c) inclusion to a shared atomic skill based on the `birthday` attribute.

## When to Use
Used for gift-packing tasks where Tea and Cookies are always required, and Birthday cards are conditionally included based on the `birthday` flag.

## Inputs / Expected Context
- Order slip with `birthday` attribute
- Shelf inventory containing items a (Tea), b (Cookies), and c (Birthday card)
- No evidence of conditions involving `member`, `first_order`, `gift_wrap`, or `courier`

## Workflow
1. Pack **a** (Tea) and **b** (Cookies) first, as their first successful inclusion earns reward points.
2. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: inclusion of item c]
3. Avoid packing **d, e, f, x, y** unless additional conditions are confirmed (not observed here).
4. Seal the box only when it contains **exactly one unit of a, b, and c** (if applicable) and no other items.

## Verification
- Confirm that **a** and **b** are always included
- Confirm that **c** is included if `birthday` is true (delegated to shared skill)
- Confirm that **d, e, f, x, y** are excluded unless explicitly required by other conditions
- Ensure task success only when the box matches required items exactly

## Constraints / Guardrails
- Does not handle conditions for `member`, `first_order`, `gift_wrap`, or `courier`
- Assumes shelf always has a (Tea), b (Cookies), and c (Birthday card) available
- Excludes items d, e, f, x, y unless explicitly required by other rules

## Output
- A gift box containing **a (Tea)**, **b (Cookies)**, and **c (Birthday card)** if `birthday` is true
- A gift box containing **a (Tea)** and **b (Cookies)** if `birthday` is false
