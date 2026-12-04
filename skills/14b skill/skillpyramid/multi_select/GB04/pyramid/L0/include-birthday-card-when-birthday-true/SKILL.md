---
name: include-birthday-card-when-birthday-true
description: |
  Lower-level atomic skill for including birthday card when `birthday` is true
---

# Include Birthday Card When Birthday is True

## Purpose
Check the `birthday` attribute and include item `c` (Birthday card) in the gift box if `birthday` is true.

## When to Use
This skill is triggered when the `birthday` attribute is explicitly marked as true on the order slip.

## Inputs / Expected Context
- Order attributes including the `birthday` boolean flag
- Access to the shelf inventory (item `c` must be available)

## Workflow
1. Evaluate the `birthday` attribute from the order slip
2. If `birthday` is true:
   - Pack item `c` (Birthday card) using `pack("c")`
3. If `birthday` is false:
   - Do not include item `c` in the gift box

## Verification
- Confirm that the gift box contains exactly one unit of item `c` when `birthday` is true
- Confirm that the gift box contains no units of item `c` when `birthday` is false

## Constraints / Guardrails
- Only applicable when `birthday` is explicitly true or false
- Does not handle other item inclusion rules
- Does not modify or check other order attributes

## Output
- A gift box containing item `c` if `birthday` is true
- A gift box without item `c` if `birthday` is false
