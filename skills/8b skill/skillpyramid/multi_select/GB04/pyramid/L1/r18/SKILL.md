---
name: multi-select-gb04-r18
description: |
  Provisional Skill: Gift Box Packing Rules with Base Gift Wrap Reuse
---

### Provisional Skill: Gift Box Packing Rules with Base Gift Wrap Reuse

#### Applicability Rules
- **a (Tea)**: Required if `gift_wrap` is true (via base skill).
- **b (Cookies)**: Required if `gift_wrap` is true (via base skill).
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `gift_wrap` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (via base skill).
- **f (Extra cushioning pad)**: No established rule (not included in this case).
- **x (Brand sticker)**: No established rule (not included in this case).
- **y (Coaster)**: No established rule (not included in this case).

#### Packing and Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: a, b, e]
2. **Pack additional items**:
   - If `birthday` is true, pack `c` (Birthday card).
   - If `gift_wrap` is true, pack `d` (Tasting sample).
3. **Seal** the box once all required items are included and no others are present.

#### Unresolved Uncertainty
- Items **f**, **x**, and **y** are not included in this case, but their inclusion conditions remain undetermined. Further examples are needed to establish rules for these items.
- The reliance on `gift_wrap` for items `a`, `b`, `d`, and `e` is based on a single example (R18). Other trajectories may reveal exceptions or additional dependencies. 

#### Cited Evidence
- **Trajectory R18**: 
  - `gift_wrap` and `birthday` are true.
  - Items `e`, `b`, `a`, `d`, and `c` are included in the sealed box.
  - No rewards for extra items or invalid calls, confirming correctness.
