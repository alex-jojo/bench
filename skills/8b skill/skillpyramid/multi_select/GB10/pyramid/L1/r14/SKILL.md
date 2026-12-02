---
name: multi-select-gb10-r14
description: |
  Gift Box Packing Rules with Conditional Item Inclusion using shared logic
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Determines required items for gift box packing by reusing conditional logic from the shared skill, with profile-specific rules for item inclusion.

## When to Use
- When applying base conditional item inclusion rules from `conditional-item-inclusion` with additional profile-specific logic for gift box packing.

## Inputs / Expected Context
- `birthday` (boolean): Birthday occasion flag
- `gift_wrap` (boolean): Gift wrapping request
- `courier` (boolean): Courier delivery flag
- `first_order` (boolean): First-time customer status
- `member` (boolean): Store membership status
- Shelf item IDs (a, b, c, d, e, f, x, y)

## Workflow
1. **Check order attributes**: Evaluate `birthday`, `gift_wrap`, `courier`, `first_order`, and `member`.
2. [reuse skill: conditional-item-inclusion | when: attributes are checked | provides: base item inclusion logic]
3. **Apply profile-specific rules**: 
   - Add `a` (Tea) if `member` is true
   - Add `b` (Cookies) if `gift_wrap` is true
   - Add `d` (Tasting sample) if `first_order` is true
   - Add `x` (Brand sticker) if `courier` is true
4. **Seal the box** when it contains exactly the required items (no extras, no omissions).

## Verification
- Confirm the box contains all required items from base logic and profile-specific rules.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes and profile rules.
