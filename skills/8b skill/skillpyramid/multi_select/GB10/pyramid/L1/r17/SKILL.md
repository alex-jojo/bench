---
name: multi-select-gb10-r17
description: |
  Skill: Gift Box Packing Policy (Profile-27) with reuse of shared gift wrap operation
---

### Skill: Gift Box Packing Policy (Profile-27)

#### Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is **true**.
- **b (Cookies)**: Required when `gift_wrap` is **true**.
- **c (Birthday card)**: Required when `birthday` is **true**.
- **d (Tasting sample)**: Required when `gift_wrap` is **true**.
- **e (Decorative ribbon)**: Required when `gift_wrap` is **true**.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is **true**.
- **x (Brand sticker)**: No evidence; untested.
- **y (Coaster)**: No evidence; untested.

#### Packing & Sealing Procedure
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: core gift wrap items]
2. If `birthday` is true, include **c (Birthday card)**.
3. If `gift_wrap` is true, include **d (Tasting sample)** and **e (Decorative ribbon)**.
4. Call `seal()` only after the box contains exactly one unit of each required item and no others.

#### Resolved Constraints
- **Confirmed inclusion**: Items **a, b, c, d, e, f** are included in the box when `gift_wrap` and `birthday` are **true** (as in R17). No conflicting evidence exists for this profile.
- **Excluded items**: **x** and **y** are not included in this case, but their conditions remain untested. Other attributes (`member`, `first_order`, `courier`) do not influence the observed items in this trajectory.

#### Unresolved Uncertainty
- **x** and **y** may depend on attributes not observed in this case (e.g., `member`, `first_order`, or other combinations). 
- No evidence rules out their inclusion in other profiles. 

#### Cited Evidence
- **Trajectory R17**: All items **a, b, c, d, e, f** are included when `gift_wrap` and `birthday` are **true**. No errors or partial rewards suggest deviations from this rule.
