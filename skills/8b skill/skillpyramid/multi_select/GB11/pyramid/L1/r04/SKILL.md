---
name: multi-select-gb11-r04
description: |
  Skill: Gift Box Packing Rules for Profile-04 with Conditional Item Inclusion
---

# Gift Box Packing Rules for Profile-04

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for Profile-04 using reusable conditional rules.

## When to Use
- When packing gift boxes for orders with Profile-04 attributes
- When items require conditional inclusion based on boolean order attributes

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `gift_wrap`, `courier`
- Shelf item IDs: 'a' (Tea), 'b' (Cookies), 'c' (Birthday card), 'd' (Tasting sample)

## Workflow
1. **Conditional item inclusion**:
   - [reuse skill: conditional-item-inclusion | when: `birthday == true` | provides: pack 'c']
   - [reuse skill: conditional-item-inclusion | when: `first_order == true` | provides: pack 'a', 'b']
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap == false` | provides: pack 'd']
2. **Seal** the box after confirming all required items are included and no extras are present

## Verification
- Confirm 'c' is packed exactly once when `birthday == true`
- Verify 'a' and 'b' are included only when `first_order == true`
- Ensure 'd' is added only when `gift_wrap == false`
- Validate no unintended items are present in the final box

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for attribute-based inclusion logic
- Only applies to items with explicitly defined attribute dependencies
- Must be paired with attribute-specific rules for complete packing logic

## Output
- A gift box containing:
  - 'c' (Birthday card) if `birthday == true`
  - 'a' (Tea) and 'b' (Cookies) if `first_order == true`
  - 'd' (Tasting sample) if `gift_wrap == false`
- No other items included unless explicitly required by additional rules
