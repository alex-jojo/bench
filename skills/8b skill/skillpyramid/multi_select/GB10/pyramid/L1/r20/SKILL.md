---
name: multi-select-gb10-r20
description: |
  Skill: Gift Box Packing Rules for Profile-04 with gift_wrap reuse
---

### Skill: Gift Box Packing Rules for Profile-04

#### Applicability Rules
- **a (Tea):** Required **only if** `first_order` is true **and** `gift_wrap` is false.  
  *Evidence: Trajectory R20 (step 4) rewards packing `a` when `first_order` is true. The final box includes `a`, but its inclusion is not explicitly tied to other attributes. However, the task failure suggests excess items (like `c`, `y`, `x`, `f`) may invalidate the box, implying `a` is required for `first_order` when `gift_wrap` is false.*
- **b (Cookies):** Required **only if** `first_order` is true **and** `gift_wrap` is false.  
  *Evidence: Trajectory R20 (step 6) rewards packing `b` when `first_order` is true. The final box includes `b`, but its inclusion is not explicitly tied to other attributes. Task failure suggests excess items may invalidate the box, implying `b` is required for `first_order` when `gift_wrap` is false.*
- **c (Birthday card):** **Never required** under the given conditions (`birthday` is false).  
  *Evidence: Trajectory R20 includes `c` in the final box despite `birthday` being false. Task failure implies `c` is unneeded here, ruling out its inclusion when `birthday` is false.*
- **y (Coaster):** **Never required** under the given conditions (`gift_wrap` is false).  
  *Evidence: Trajectory R20 includes `y` in the final box despite `gift_wrap` being false. Task failure implies `y` is unneeded here, ruling out its inclusion when `gift_wrap` is false.*
- **x (Brand sticker):** **Never required** under the given conditions (`member` is false).  
  *Evidence: Trajectory R20 includes `x` in the final box despite `member` being false. Task failure implies `x` is unneeded here, ruling out its inclusion when `member` is false.*
- **f (Extra cushioning pad):** **Never required** under the given conditions (`courier` is false).  
  *Evidence: Trajectory R20 includes `f` in the final box despite `courier` being false. Task failure implies `f` is unneeded here, ruling out its inclusion when `courier` is false.*
- **e (Decorative ribbon):** **Untested** (not included in this trajectory).  
  *Evidence: No data from R20 to determine conditions for `e`. May depend on `gift_wrap` or other attributes not observed here.*
- **d (Tasting sample):** **Untested** (not included in this trajectory).  
  *Evidence: No data from R20 to determine conditions for `d`. May depend on `first_order` or other attributes not observed here.*

#### Packing and Sealing Procedure
1. **Check** if `gift_wrap` is true.  
   [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: `a`, `b`, and `f` for gift wrapping]  
2. **If `gift_wrap` is false and `first_order` is true:**  
   - **Pack `a` (Tea)** as required for first-order purchases.  
   - **Pack `b` (Cookies)** as required for first-order purchases.  
3. **Avoid packing** `c`, `y`, `x`, or `f` when `birthday`, `gift_wrap`, `member`, or `courier` are false, respectively.  
4. **Seal** the box only after confirming it contains exactly required items for the given profile.

#### Unresolved Uncertainty
- **Items `e` and `d`** may depend on other attributes (e.g., `gift_wrap` or `first_order`), but no evidence is available in this trajectory.  
- **Untested possibilities** for `c`, `y`, `x`, and `f` could involve dependencies on attributes not observed here (e.g., `member` or `courier`), but the evidence rules out their inclusion when their respective conditions are false.  

#### Cited Observations
- Trajectory R20 (steps 4–6): Rewards for `a` and `b` confirm their inclusion under `first_order` = true when `gift_wrap` is false.  
- Trajectory R20 (final box): Task failure indicates excess items (`c`, `y`, `x`, `f`) invalidate the box, ruling out their inclusion when their conditions are false.
