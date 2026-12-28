---
name: multi-select-gb06-r17
description: |
  When to use multi-select-gb06-r17.
---

### Skill: Gift Box Packing Rules for Profile-15

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true (packed in R17).
- **b (Cookies):** Required when `gift_wrap` is true (packed in R17).
- **c (Birthday card):** Always required when `birthday` is true (not packed in R17, leading to failure).
- **d (Tasting sample):** Untested; may be optional or context-dependent.
- **e (Decorative ribbon):** Always required when `gift_wrap` is true (packed in R17).
- **f (Extra cushioning pad):** Untested; may be optional or context-dependent.
- **x (Brand sticker):** Always required when `member` is true (not packed in R17, leading to failure).
- **y (Coaster):** Always required when `first_order` is true (packed in R17).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: any of the attributes (first_order, courier, gift_wrap, birthday, member) are true | provides: packing based on attributes]
2. **Seal** only after confirming the box contains exactly one unit of every required item and no extras.

**Unresolved Uncertainty:**
- **d (Tasting sample)** and **f (Extra cushioning pad)**: No evidence confirms their inclusion. They may be optional or depend on unrecorded factors.
- **x (Brand sticker)**: Not included in R17 despite `member` being true. This suggests a possible exception or untested condition.

**Key Evidence:**
- **R17** failed because **c** and **x** were missing despite `birthday` and `member` being true. This rules out their optional status in this context.
- **e** and **y** were correctly included, aligning with `gift_wrap` and `first_order` requirements.
