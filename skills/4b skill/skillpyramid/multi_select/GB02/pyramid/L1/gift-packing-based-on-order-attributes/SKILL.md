---
name: gift-packing-based-on-order-attributes
description: |
  Abstract skill for gift packing using boolean order attributes to determine item inclusion and sealing
---

# Gift Packing Based on Order Attributes

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## When to Use
When packing gifts for orders with defined boolean attributes that influence item requirements.

## Inputs / Expected Context
- Boolean order attributes: birthday, first_order, gift_wrap, courier, member
- Item availability from the shelf
- Current box state for packing

## Workflow
1. Evaluate boolean attributes to determine required items
2. Pack items based on attribute conditions (up to two attributes per item)
3. Seal the box only when it contains exactly one unit of every required item and no others

## Verification
- Confirm box contains exactly the required items
- Ensure no extra items are packed
- Verify sealing occurs only after all required items are present

## Constraints / Guardrails
- Items are required based on up to two attributes
- Sealing is prohibited until all required items are confirmed
- Policy allows for items to be required by multiple attribute combinations
- Unresolved items are not packed unless confirmed by evidence

## Output
A sealed gift box containing exactly the required items based on order attributes, with no extra items.
