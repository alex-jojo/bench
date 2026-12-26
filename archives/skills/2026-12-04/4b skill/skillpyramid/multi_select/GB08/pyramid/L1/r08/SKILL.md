---
name: multi-select-gb08-r08
description: |
  Gift Packing Skill for Profile-30
---

# Gift Packing Skill for Profile-30

## Purpose
Packs items based on delivery method and order attributes, delegating courier-specific packing to a reusable skill.

## When to Use
When courier delivery is true and the task requires packing items a (Tea), b (Cookies), and f (Extra cushioning pad).

## Inputs / Expected Context
- Current order attributes, including courier status, gift_wrap, first_order, and member status.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]  
2. Pack `y` (Coaster) if `gift_wrap` is true.  
3. Seal the box only when it contains exactly one unit of each required item (as determined by the above rules).  

## Verification
Check that the box contains exactly one unit of a, b, f, and y (if applicable) with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.  
- Does not handle other conditions like birthday or first_order.  
- Sealing is restricted to complete, valid boxes.

## Output
A sealed box containing one unit each of a, b, f, and y (if applicable), with no extra items.
