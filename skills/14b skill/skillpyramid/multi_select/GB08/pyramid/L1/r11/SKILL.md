---
name: multi-select-gb08-r11
description: |
  Provisional Skill for Gift Packing (Profile-14) with Reuse for Courier Cushioning
---

# Provisional Skill for Gift Packing (Profile-14)

#### Applicability Rules
- **Item a (Tea)**: Required when `first_order` is true. Observed in R11 (successful pack, reward 1).
- **Item b (Cookies)**: Required when `gift_wrap` is true. Observed in R11 (successful pack, reward 1).
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true. Observed in R11 (successful pack, reward 1).
- **Items c (Birthday card), d (Tasting sample), x (Brand sticker), y (Coaster)**: Not required in this profile (no evidence of inclusion in successful boxes).

#### Packing and Sealing Procedure
1. Pack **a (Tea)** and **b (Cookies)** when `first_order` is true and `gift_wrap` is true.
2. Pack **e (Decorative ribbon)** when `gift_wrap` is true.
3. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier is true | provides: adds item f]
4. Seal the box **only** when containing exactly one unit of a, b, e, and f (if courier is true).

#### Unresolved Uncertainty
- **Item f** (Extra cushioning pad): Now conditionally included via reuse reference when `courier: true`. Previously untested but now explicitly managed through delegation.
- **Other attributes** (`member`, `courier`): `courier` is now explicitly linked to item f via reuse reference in step 3.

#### Cited Observations
- R11: Task failed with box `[a, e, f, b]` (reward 0 for sealing). Suggests excess or missing items, but now f is conditionally included via reuse reference when courier is true.
