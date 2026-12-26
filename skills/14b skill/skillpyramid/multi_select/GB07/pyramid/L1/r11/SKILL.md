---
name: multi-select-gb07-r11
description: |
  Provisional Gift-Packing Skill with Reused Conditional Logic
---

# Provisional Gift-Packing Skill

## Purpose
Pack Tea and Cookies for first-time orders, delegating conditional packing of Birthday card, Decorative ribbon, and Extra cushioning pad to shared logic.

## When to Use
When handling orders with `first_order` attribute true and potential `courier` delivery or `birthday` occasion.

## Inputs / Expected Context
Order slip with attributes: `first_order` (bool), `courier` (bool), and `birthday` (bool) if applicable.

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Seal the box after adding these items.

## Verification
- Items **a** and **b** are present only when `first_order` is true.
- Items **c**, **e**, and **f** follow the rules defined in the reused `conditional-item-pack` skill.

## Constraints / Guardrails
- Do not pack items **d**, **x**, **y**, or extra copies of **a**, **b**, **c**, **e**, **f**.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of **a** and **b** (if `first_order` is true) plus any items **c**, **e**, or **f** determined by the `conditional-item-pack` skill.
