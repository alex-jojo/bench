---
name: pack-extra-cushioning-pad-for-courier
description: |
  Pack extra cushioning pad (f) when courier delivery is required
---

# Pack Extra Cushioning Pad for Courier Delivery

## Purpose
Ensure the extra cushioning pad (item f) is included in the gift box when the order specifies courier delivery.

## When to Use
When the order attribute `courier` is true (delivery via courier service).

## Inputs / Expected Context
- Order attributes, specifically the `courier` flag (true or false).

## Workflow
1. Check if the order has `courier: true`.
2. If true, pack one unit of item `f` (Extra cushioning pad).
3. Do not pack item `f` if `courier: false`.

## Verification
- Confirm that item `f` is present in the box when `courier: true`.
- Ensure item `f` is not included when `courier: false`.

## Constraints / Guardrails
- This skill only applies to courier delivery scenarios (`courier: true`).
- Does not handle other items or conditions beyond the `courier` attribute.

## Output
- One unit of item `f` (Extra cushioning pad) added to the box if `courier: true`.

[reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery required | provides: item f inclusion]
