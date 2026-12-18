---
name: multi-select-gb11-r20
description: |
  Gift Packing Skill for Profile-06 with conditional item inclusion
---

## Gift Packing Skill for Profile-06

### Applicability Rules
- **a (Tea):** Included when `member` and `first_order` are true
- **b (Cookies):** Included when `member` and `first_order` are true
- **d (Tasting sample):** Included when `member` and `first_order` are true
- **c (Birthday card):** Untested; no evidence in R20
- **e (Decorative ribbon):** Untested; no evidence in R20
- **f (Extra cushioning pad):** Untested; no evidence in R20
- **x (Brand sticker):** Untested; no evidence in R20
- **y (Coaster):** Untested; no evidence in R20

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `member` is true and `first_order` is true | provides: conditional inclusion of a, b, d]
2. Call `seal()` only after confirming the box contains exactly these three items.

### Unresolved Uncertainty
- The inclusion of **a, b, d** is tied to `member` and `first_order` in this single example, but no other profiles are available to validate or refute this rule.
- Other items (**c, e, f, x, y**) may have different conditions not observed here. For instance, `gift_wrap` could influence **e** or **c**, but no data exists to confirm this.
- A failed attempt with identical attributes (e.g., `member=true`, `first_order=true`) could reveal contradictions, but no such data is provided.
