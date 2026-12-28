---
name: multi-select-gb06-r02
description: |
  When to use multi-select-gb06-r02.
---

### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **a (Tea), b (Cookies), d (Tasting sample):** Required when `first_order` is true.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: gift_wrap is true | provides: pack e]
2. [reuse skill: attribute-driven-packing | when: first_order is true | provides: pack a, b, d]
3. Seal the box only after all required items are packed (exactly one unit of each required item, no extras).

**Unresolved Uncertainties:**
- The inclusion of `a`, `b`, and `d` may also depend on other attributes (e.g., `member` or `birthday`), but the evidence only confirms their inclusion when `first_order` is true. 
- The role of `gift_wrap` in requiring `e` is confirmed, but no evidence exists for other items being tied to `gift_wrap` or `courier`.

**Citations:**
- Trajectory `R02` (step 5): `e` is packed and sealed when `gift_wrap` is true.
- Trajectory `R02` (steps 3–4): `a`, `b`, and `d` are packed when `first_order` is true.
