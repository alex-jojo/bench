---
name: multi-select-gb11-r12
description: |
  Skill: Gift Box Packing Rules for Profile-21 with conditional item inclusion
---

# Gift Box Packing Rules for Profile-21 with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion logic for Profile-21, delegating core rules to a shared skill while adding unique requirements for first_order.

## When to Use
- When packing a gift box for Profile-21 with conditional item requirements
- When order attributes like `first_order` or `courier` are known

## Inputs / Expected Context
- Order attributes: `first_order`, `courier`, `gift_wrap`, `birthday`, `member`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. **Reuse Conditional Logic:**  
   [reuse skill: conditional-item-inclusion | when: first_order or courier | provides: conditional item inclusion]  
2. **Add Unique Rule:** If `first_order` is true, pack `a` (Tea).  
3. **Sealing:** Call `seal()` only after confirming the box contains exactly the required items.  

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Assumes `conditional-item-inclusion` handles base rules for `gift_wrap`, `birthday`, and `member`
- Does not include items like `y` (Coaster) which are never required
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes
