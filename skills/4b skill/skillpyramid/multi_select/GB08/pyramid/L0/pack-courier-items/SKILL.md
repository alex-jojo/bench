---
name: pack-courier-items
description: |
  Packs items a (Tea), b (Cookies), and f (Extra cushioning pad) when courier delivery is true.
---

# Pack Courier Items

## Purpose
Provides a reusable operation to pack essential items for courier delivery.

## When to Use
When courier delivery is true and the task requires packing items a, b, and f.

## Inputs / Expected Context
- Current order attributes, including courier status.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. Seal the box only after confirming exactly one unit of each is present.

## Verification
Check that the box contains exactly one unit of a, b, and f with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.
- Does not handle other conditions like birthday or first_order.

## Output
A sealed box containing one unit each of a, b, and f.
