---
name: multi-select-gb07-r14
description: |
  Provisional Skill for Gift Box Packing with Reused Conditional Items
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack items a (Tea) and b (Cookies) for members on their first order, delegating conditional item inclusion to shared logic.

## When to Use
When `member` is true and `first_order` is true, with potential `birthday`, `gift_wrap`, or `courier` attributes.

## Inputs / Expected Context
Order slip with attributes: `member` (bool), `first_order` (bool), `birthday` (bool), `gift_wrap` (bool), `courier` (bool)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `member` is true and `first_order` is true.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Seal the box only when it contains exactly one unit of each required item (a, b, and any items from the reused skill) and no extras.

## Verification
- Item **a** and **b** are present only when `member` is true and `first_order` is true.
- Items **c**, **e**, and **f** are present only when their respective attributes (`birthday`, `gift_wrap`, `courier`) are true, as enforced by the reused skill.
- Item **y (Coaster)** is not packed under these conditions.

## Constraints / Guardrails
- Do not pack items **d**, **x**, **y**, or extra copies of **a**, **b**, **c**, **e**, **f**.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of **a** and **b** (when `member` and `first_order` are true), plus one unit each of **c**, **e**, or **f** based on their respective attributes.
