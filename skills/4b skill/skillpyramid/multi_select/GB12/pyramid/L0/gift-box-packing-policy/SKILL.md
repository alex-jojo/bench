---
name: gift-box-packing-policy
description: |
  Abstract policy for packing gift boxes based on order attributes and sealing conditions
---

# Gift Box Packing Policy

## Purpose
Provides a unified framework for determining required items and sealing conditions based on order attributes.

## When to Use
When packing gift boxes for orders with attributes: member (boolean), first_order (boolean), birthday (boolean), courier (boolean), gift_wrap (boolean).

## Inputs / Expected Context
- Order attributes: member (boolean), first_order (boolean), birthday (boolean), courier (boolean), gift_wrap (boolean)

## Workflow
1. [reuse skill: multi-select-gb12-r20 | when: gift_wrap is true, courier is true, and first_order is true | provides: e, x, f]
2. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Box contains exactly one unit of each required item
- No extra items are present
- All required items are included

## Constraints / Guardrails
- Items are packed based on explicit attribute conditions
- Sealing is restricted to exact one-unit per required item
- No item can be removed after packing
- Policy applies to all order profiles

## Output
A sealed gift box containing exactly one unit of each required item based on order attributes.
