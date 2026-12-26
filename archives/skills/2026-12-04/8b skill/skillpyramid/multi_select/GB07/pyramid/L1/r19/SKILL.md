---
name: multi-select-gb07-r19
description: |
  Gift Box Packing Skill with Conditional Item Inclusion
---

# Gift Box Packing Skill

## Applicability Rules
- **a (Tea)**: Always required.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Always required.
- **x (Brand sticker)**: Required if `member` is true.
- **y (Coaster)**: Required if `member` is true.

## Packing & Sealing Procedure
1. **Always pack** `a` and `f` using direct `pack()` calls.
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]
3. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]
4. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack d]
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]
6. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack x]
7. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack y]
8. **Seal** only after confirming the box contains exactly the required items with no extras.

## Unresolved Uncertainty
- **Item `d` (Tasting sample)**: The recorded attempt included `d` when `courier` was false, but no other examples exist to confirm whether `d` is never required. This could indicate an untested possibility (e.g., `d` might be required for other attributes not observed here) or a mistake in the recorded attempt.  
- **Item `x` (Brand sticker)**: The recorded attempt omitted `x` despite `member` being true, but this may reflect an error in the attempt rather than a rule violation. Further examples are needed to confirm whether `x` is always required for members.  
- **Item `e` (Decorative ribbon)**: The recorded attempt included `e` when `gift_wrap` was false, suggesting either an incorrect inclusion or an untested rule (e.g., `e` might be required for other attributes).
