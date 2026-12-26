---
name: multi-select-gb01-r03
description: |
  Gift-Packing Skill for Profile-02 with conditional item inclusion
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack required items **a (Tea)** and **b (Cookies)** for Profile-02 while delegating conditional item inclusion to a reusable atomic skill.

## When to Use
This skill applies to Profile-02 orders where:
- **a (Tea)** and **b (Cookies)** are explicitly required
- Order attributes `birthday`, `gift_wrap`, and `courier` may or may not be true

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf availability for items **a**, **b**, **c**, **e**, and **f**

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** as required for Profile-02.
2. [reuse skill: conditional-item-inclusion | when: order attributes are checked | provides: conditional item inclusion]
3. Seal the box after packing exactly one unit of **a** and **b**, plus any conditionally added items from the reuse skill.

## Verification
- Confirm **a** and **b** are present (required for Profile-02).
- Confirm **c** is present if `birthday` is true.
- Confirm **e** is present if `gift_wrap` is true.
- Confirm **f** is present if `courier` is true.
- Ensure no extra copies of any items are added.

## Constraints / Guardrails
- This skill only applies to Profile-02 and requires further validation across multiple trajectories.
- Does not override the required inclusion of **a** and **b**.
- Relies on the `conditional-item-inclusion` skill for handling attribute-based items **c**, **e**, and **f**.

## Output
A gift box containing:
- Exactly one unit of **a (Tea)** and **b (Cookies)**
- Optionally one unit of **c**, **e**, or **f** based on order attributes
- No extraneous items outside these rules
