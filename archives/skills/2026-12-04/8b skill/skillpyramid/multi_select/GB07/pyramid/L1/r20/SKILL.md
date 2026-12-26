---
name: multi-select-gb07-r20
description: |
  Skill: Gift Box Packing Rules with Conditional Item Inclusion
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Applies conditional item inclusion rules based on order attributes to pack a gift box according to specific business policies.

## When to Use
- When packing a gift box with conditional item requirements based on order attributes like `first_order`, `member`, `birthday`, etc.

## Inputs / Expected Context
- Order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]  
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]  
3. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack a]  
4. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack b]  
5. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]  
6. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]  
7. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]  
8. Seal the box only after including all required items (no extras).  

## Unresolved Uncertainty
- `a` and `b` could be tied to `member` instead of `first_order` (no conflicting evidence yet).  
- `f` could depend on `first_order` instead of `courier` (no evidence to rule out).  
- `c` is excluded when `birthday` is false, but its inclusion rule remains untested.  
- `d`, `x`, and `y` are not included in this case; their conditions are unresolved.  

## Cited Evidence
- `gift_wrap` (true) → `e` included.  
- `courier` (true) → `f` included.  
- `first_order` (true) and `member` (true) → `a` and `b` included.  
- `birthday` (false) → `c` excluded.  

## Constraints / Guardrails
- Only valid shelf items can be packed.  
- Attributes must be one of the defined order attributes.  
- Items `d`, `x`, and `y` are not included in this policy.  

## Output
- A gift box containing items conditionally included based on order attributes.  
- Sealed only when the box contains exactly the required items with no extras.
