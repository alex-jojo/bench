---
name: multi-select-gb07-r05
description: |
  Skill: Gift Box Packing Policy (Provisional) with conditional item reuse
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack items a (Tea) and b (Cookies) when courier is true, while delegating conditional packing of c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) to a shared rule.

## When to Use
When processing orders with attributes: courier (bool), gift_wrap (bool), birthday (bool)

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `courier` is true (observed in R05).
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Avoid **d (Tasting sample)** when `gift_wrap` is false (R05: incorrect inclusion led to task failure).
4. Seal the box only when all required items are included and no unneeded items are present.

## Verification
- Item a and b are present only when courier is true.
- Item d is excluded when gift_wrap is false.

## Constraints / Guardrails
- Do not pack items d, x, y, or extra copies of a, b, c, e, f.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of items a, b (when courier is true) and items c, e, f (when their respective attributes are true), with no unneeded items.
