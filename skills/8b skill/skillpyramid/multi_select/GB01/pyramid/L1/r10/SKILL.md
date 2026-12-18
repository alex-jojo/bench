---
name: multi-select-gb01-r10
description: |
  Gift Box Packing Skill (Provisional) with conditional item inclusion
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required if `birthday` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday, gift_wrap, courier | provides: conditional item inclusion for c, e, f]
2. Seal the box only after confirming all required items are included and no extras are present.

## Verification
- Confirm items `c`, `e`, and `f` are included exactly when their corresponding attributes are true.
- Ensure no other items are added unless explicitly required by other skills.

## Constraints / Guardrails
- Only handles items c, e, and f based on the specified attributes.
- Does not manage inclusion of a, b, d, x, y (covered in other skills).
- Requires explicit attribute checks for each item.

## Output
- A box containing exactly items c, e, and f when their respective attributes are true, with no additional items.
