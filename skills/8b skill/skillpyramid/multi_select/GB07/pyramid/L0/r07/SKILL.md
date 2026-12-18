---
name: multi-select-gb07-r07
description: |
  Skill: Gift Box Packing Rules
---

### Skill: Gift Box Packing Rules

#### Applicability
- **a (Tea)**: Required if `gift_wrap` is true (tentative, based on inclusion in this case).
- **b (Cookies)**: Required if `gift_wrap` is true (tentative, based on inclusion in this case).
- **c (Birthday card)**: Not required in this case (birthday is true, gift_wrap is true, but excluded). Unresolved: May depend on additional attributes (e.g., `member` or `first_order`).
- **d (Tasting sample)**: No evidence for inclusion or exclusion. Unresolved.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (confirmed in R07).
- **f (Extra cushioning pad)**: Required if `courier` is true (confirmed in R07).
- **x (Brand sticker)**: No evidence for inclusion or exclusion. Unresolved.
- **y (Coaster)**: No evidence for inclusion or exclusion. Unresolved.

#### Packing and Sealing Procedure
1. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
2. **Pack** `f` (Extra cushioning pad) if `courier` is true.
3. **Pack** `a` (Tea) and `b` (Cookies) if `gift_wrap` is true (tentative, based on R07).
4. **Seal** the box when it contains exactly the required items (no extras or omissions).

#### Unresolved Uncertainty
- **Birthday card (c)**: Excluded in this case despite `birthday` and `gift_wrap` being true. Could depend on untested factors (e.g., `member` status).
- **Other items (d, x, y)**: No evidence to determine inclusion conditions. May require additional examples or attributes.
