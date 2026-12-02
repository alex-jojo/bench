---
name: conditional-item-inclusion
description: |
  Apply conditional rules to include specific items in the gift box based on order attributes
---

# Conditional Item Inclusion

## Purpose
Apply conditional rules to include specific items in the gift box based on order attributes.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `gift_wrap`, `courier`, `birthday`, `member`, or `first_order` are known

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`, `birthday`, `member`, `first_order`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
[reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon and brand sticker]
[reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad]
[reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card]
[reuse skill: conditional-item-inclusion | when: member is true | provides: cookies and tea]
[reuse skill: conditional-item-inclusion | when: first_order is true | provides: cookies and tasting sample]

1. **If `gift_wrap` is true**:
   - Pack `e` (Decorative ribbon)
   - Pack `x` (Brand sticker)
2. **If `courier` is true**:
   - Pack `f` (Extra cushioning pad)
3. **If `birthday` is true**:
   - Pack `c` (Birthday card)
4. **If `member` is true**:
   - Pack `b` (Cookies)
   - Pack `a` (Tea)
5. **If `first_order` is true**:
   - Pack `b` (Cookies)
   - Pack `d` (Tasting sample)

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Does not include items like `y` (Coaster) which are never required
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes
