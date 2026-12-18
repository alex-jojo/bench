---
name: multi-select-gb10-r01
description: |
  Skill: Gift Box Packing Policy for Birthday and Gift Wrap Orders with Reused Atomic Operation
---

### Skill: Gift Box Packing Policy for Birthday and Gift Wrap Orders with Reused Atomic Operation

#### Applicability Rules:
- **a (Tea):** Required when `gift_wrap` is true (handled via [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]).
- **b (Cookies):** Required when `gift_wrap` is true (handled via [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]).
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true (handled via [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]).
- **x (Brand sticker):** Required when `courier` is true.
- **y (Coaster):** Never required (evidence rules this out in R01).

#### Packing and Sealing Procedure:
1. **Check** if `gift_wrap` is true. If yes, call [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f].
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Pack** `c` (Birthday card) if `birthday` is true.
4. **Pack** `x` (Brand sticker) if `courier` is true.
5. **Avoid** `y` (Coaster).
6. **Seal** only when the box contains exactly the required items (no extras).

#### Unresolved Uncertainty:
- **Item `d` (Tasting sample):** No evidence in R01 confirms or rules out its inclusion. It may depend on attributes not observed in this case (e.g., `first_order` or `member` status).  
- **Item `x` (Brand sticker):** While `courier` is true in R01, `x` was not included. This could indicate a policy exception or an untested interaction between `courier` and other attributes.  

#### Cited Evidence:
- **R01:** The sealed box included `y` (reward 0) and excluded `e` and `x`, leading to `task_success`: false. This rules out `y` and confirms `e`/`x` are required for `gift_wrap`/`courier`.  
- **Untested Possibility:** `x` might require additional conditions (e.g., `first_order`), but no evidence exists to confirm this.
