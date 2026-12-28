---
name: multi-select-gb06-r19
description: |
  When to use multi-select-gb06-r19.
---

### Skill: Birthday and Member-Related Packing

**Applicability:**
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `member` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `birthday` is true.
- **d (Tasting sample)**: Unresolved; not included in this profile.
- **f (Extra cushioning pad)**: Unresolved; not included in this profile.
- **x (Brand sticker)**: Unresolved; not included in this profile.
- **y (Coaster)**: Unresolved; not included in this profile.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: member is true and birthday is true | provides: attribute-driven packing based on order attributes]
2. **Seal** the box only when it contains exactly one unit of each required item (a, b, c, e) and no others.

**Unresolved Uncertainty:**
- Items **d**, **f**, **x**, and **y** are not included in the successful box for this profile. Their inclusion may depend on untested conditions (e.g., `gift_wrap`, `courier`, or `first_order`), but no evidence from this trajectory confirms their necessity.
- The inclusion of `a` and `b` is tied to `member` being true, but this rule is untested in other profiles (e.g., when `member` is false).

**Cited Evidence:**
- **R19**: The successful box includes `a`, `b`, `c`, and `e` when `birthday` is true and `member` is true. No other items are included, suggesting these are the only required items for this profile.
