---
name: attribute-driven-item-inclusion-schema
description: |
  High-level schema for conditional item inclusion based on order attributes
---

# Attribute-Driven Item Inclusion Schema

## Purpose
Define the overarching principle of evaluating order attributes to determine required gift box items

## When to Use
For all gift-packing tasks where item inclusion depends on order attributes (member, birthday, first_order, gift_wrap, courier)

## Inputs / Expected Context
- Order slip with attributes: member, birthday, first_order, gift_wrap, courier
- Shelf inventory of items a-z

## Workflow
1. Evaluate order attributes to determine required items:
   - [reuse skill: member-based-inclusion | when: member=true | provides: Tea, Cookies, Tasting sample]
   - [reuse skill: courier-based-inclusion | when: courier=true | provides: Extra cushioning pad]
   - [reuse skill: birthday-card-inclusion | when: birthday=true | provides: Birthday card]
   - [reuse skill: gift-wrap-ribbon-inclusion | when: gift_wrap=true | provides: Decorative ribbon]
2. Combine required items from all applicable attributes
3. Seal box containing exactly one unit of each required item

## Verification
- Confirm box contains all items required by active attributes
- Ensure no items are included that aren't triggered by any attribute

## Constraints / Guardrails
- Do not include items unless explicitly required by an attribute
- Do not assume default inclusions beyond attribute-driven rules
- Maintain atomic separation between attribute-specific inclusions

## Output
A gift box containing exactly one unit of each item required by the active order attributes, with no extraneous items
