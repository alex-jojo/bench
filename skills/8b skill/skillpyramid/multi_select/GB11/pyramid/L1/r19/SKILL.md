---
name: multi-select-gb11-r19
description: |
  Gift Box Packing Skill with Conditional Item Inclusion (Profile-Specific Rules)
---

# Gift Box Packing Skill with Conditional Item Inclusion

## Purpose
Pack a gift box with items conditionally required based on order attributes, incorporating shared logic for core conditions while applying profile-specific rules.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `gift_wrap`, `first_order`, or `courier` are known

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `courier`
- Shelf item IDs: a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap=true or first_order=true | provides: conditional item inclusion]
2. If `gift_wrap` is true:
   - Pack `a` (Tea) explicitly (shared skill does not include this rule)
3. If `first_order` is true:
   - Pack `d` (Tasting sample) explicitly (shared skill includes this but requires confirmation)
4. Avoid packing `y` (Coaster) unless explicitly required by other attributes

## Verification
- Confirm `a` (Tea) is included when `gift_wrap` is true
- Ensure `d` (Tasting sample) is included when `first_order` is true
- Verify no unneeded items like `y` (Coaster) are packed

## Constraints / Guardrails
- Assumes `conditional-item-inclusion` handles base conditions
- Explicitly overrides shared skill's exclusion of `a` (Tea) under `gift_wrap`
- Maintains exclusion of `y` (Coaster) per profile rules

## Output
- A box containing items required by `gift_wrap`, `first_order`, and profile-specific rules
