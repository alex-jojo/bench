---
name: multi-select-gb08-r04
description: |
  Gift Packing for Profile-18 (R04)
---

# Gift Packing for Profile-18 (R04)

## Purpose
Packs items based on order attributes for courier delivery and member status.

## When to Use
When `member` is true, `courier` is true, and `birthday` is false.

## Inputs / Expected Context
- Current order attributes: `member`, `courier`, `birthday`, `gift_wrap`, `first_order`

## Workflow
1. Pack items based on the order attributes:  
   - If `member` is true, pack **a** and **b**.  
   - If `courier` is true, [reuse skill: pack-courier-items | when: courier is true | provides: packing a, b, f].  
   - If `birthday` is true, pack **c**.  
2. Seal the box only when it contains exactly one unit of each required item and no others.  

## Verification
Check that the box contains exactly one unit of each required item with no extras.

## Constraints / Guardrails
- Only applicable when `courier` is true.  
- Does not handle `gift_wrap` or `first_order` conditions.  

## Output
A sealed box containing one unit each of a, b, f (when courier is true) and c (when birthday is true).
