---
name: multi-select-gb03-r11
description: |
  Provisional Gift-Packing Skill with Delegated Conditional Inclusion
---

# Provisional Gift-Packing Skill with Delegated Conditional Inclusion

## Purpose
Handle gift box packing with explicit delegation of birthday/gift-wrap logic to a shared skill, while maintaining task-specific rules for other items.

## When to Use
When processing orders with attributes `birthday`, `first_order`, `gift_wrap`, or `courier` that may require conditional inclusion of items beyond the shared logic.

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `gift_wrap`, `courier`
- Shelf availability of all items (a-y)
- [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` | provides: automatic inclusion of `c`/`e` based on order attributes]

## Workflow
1. Use `pack(item)` to add one unit of each required item.
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` | provides: automatic inclusion of `c`/`e` based on order attributes]
3. Seal the box with `seal()` only when the box contains exactly one unit of every required item (no extras, no omissions).
4. Do not include items not explicitly required by the order attributes or the delegated conditional rules.

## Verification
- Confirm `c` is present when `birthday: true`
- Confirm `e` is present when `gift_wrap: true`
- Validate `d` inclusion matches `gift_wrap` or `first_order` conditions
- Verify `f` inclusion aligns with `courier` status
- Ensure no unrequired items (x, y, etc.) are included

## Constraints / Guardrails
- Must use exact item IDs from the shelf
- Cannot include items not explicitly required by conditions
- Must follow strict 12-call limit including seals
- Must maintain exact quantity counts for required items

## Output
A sealed gift box containing exactly one unit of every required item based on order attributes, with no extraneous items.
