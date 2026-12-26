---
name: multi-select-gb08-r05
description: |
  Gift Packing for Birthday Orders with courier delivery integration
---

# Gift Packing for Birthday Orders

## Purpose
Provides a reusable operation to pack essential items for birthday orders with courier delivery.

## When to Use
When courier delivery is true and the task requires packing items a (Tea), b (Cookies), f (Extra cushioning pad), c (Birthday card), d (Tasting sample), and ensuring correct quantities.

## Inputs / Expected Context
- Current order attributes including courier status, birthday, first_order, and gift_wrap.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
2. Pack `c` when `birthday` is true.
3. Pack `d` when `gift_wrap` is false.
4. Pack `f` when `first_order` is false.
5. Seal the box only after confirming it contains exactly one unit of each required item (a, b, c, d, f) and no extras.

## Verification
Check that the box contains exactly one unit of a, b, c, d, and f with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.
- Does not handle other conditions like birthday or first_order beyond delegation.
- Ensures no extra items are packed beyond the specified requirements.

## Output
A sealed box containing one unit each of a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), and f (Extra cushioning pad) when applicable.
