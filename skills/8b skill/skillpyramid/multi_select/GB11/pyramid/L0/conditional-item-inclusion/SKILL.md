---
name: conditional-item-inclusion
description: |
  Reusable logic for conditionally including items based on order attributes
---

# Conditional Item Inclusion

## Purpose
Determine whether to pack an item based on the truth value of a specified order attribute.

## When to Use
- When an item's inclusion depends on a boolean attribute (e.g., `gift_wrap`, `birthday`, `courier`)
- When an item should be excluded if an attribute is false (e.g., `gift_wrap` false → exclude `f`)

## Inputs / Expected Context
- Item ID (shelf ID)
- Attribute name (e.g., `gift_wrap`, `birthday`, `courier`)
- Attribute value (true/false)

## Workflow
1. If the attribute value is true, pack the item using `pack(item)`.
2. If the attribute value is false, do not pack the item.
3. This rule applies only to items explicitly linked to the attribute in the skill's applicability rules.

## Verification
- Confirm the item is packed exactly once when the attribute is true.
- Ensure the item is excluded when the attribute is false.

## Constraints / Guardrails
- Only applies to items with explicitly defined attribute dependencies.
- Does not handle complex attribute combinations or exceptions.
- Must be paired with attribute-specific rules for complete packing logic.

## Output
- A single unit of the item if the attribute is true.
- No inclusion of the item if the attribute is false.

[reuse skill: conditional-item-inclusion | when: attribute-based inclusion | provides: conditional packing]
