---
name: multi-select-gb09-r04
description: |
  Provisional Skill for Gift Packing with Reuse
---

### Provisional Skill for Gift Packing with Reuse

#### Applicability Rules
- **Item `a` (Tea)**: Required when `first_order` is false (observed in R04). Not required when `first_order` is true (untested).
- **Item `b` (Cookies)**: Required when `first_order` is false (observed in R04). Not required when `first_order` is true (untested).
- **Item `c` (Birthday card)**: Required when `birthday` is true (observed in R04). Not required when `birthday` is false (untested).
- **Item `d` (Tasting sample)**: Not required when `gift_wrap` is false (observed in R04, excluded in successful cases). Possibly required when `gift_wrap` is true (untested).
- **Item `e` (Decorative ribbon)**: Not required when `gift_wrap` is false (observed in R04, excluded in successful cases). Possibly required when `gift_wrap` is true (untested).
- **Item `f` (Extra cushioning pad)**: Required when `courier` is true ([reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]).
- **Item `x` (Brand sticker)**: Not required when `member` is false (observed in R04, excluded in successful cases). Possibly required when `member` is true (untested).
- **Item `y` (Coaster)**: No evidence in R04. Untested.

#### Packing and Sealing Procedure
1. Pack exactly one unit of each required item (based on the above rules).
2. Do not pack items not explicitly required by the order attributes.
3. Seal the box only when the box contains **exactly** the required items and no extras.

#### Observations from R04
- The box included `d`, `x`, and `e`, which were not required for the profile (`gift_wrap` false, `member` false, `first_order` false). These extras caused the task to fail (`task_success`: false).
- The correct box for this profile should contain only `a`, `b`, and `c` (Tea, Cookies, Birthday card).

#### Unresolved Uncertainty
- Whether `d`, `e`, or `x` are ever required under different attribute combinations (e.g., `gift_wrap` true, `member` true).
- No evidence for `y` in this record. Its inclusion conditions remain untested.
