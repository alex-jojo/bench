---
name: multi-select-gb04-r06
description: |
  Gift-Packing Skill for Profile-29
---

### Gift-Packing Skill for Profile-29

#### Inclusion Conditions
- **c (Birthday card)**: Required when `birthday` is true (observed in R06, step 1, reward: 1).
- **b (Cookies)**: Required under unknown conditions (R06, step 3, reward: 1; task failure implies possible over/under-packing).
- **f (Extra cushioning pad)**: Required when `courier` is true (R06, step 2, reward: 1).
- **Other items (a, d, e, x, y)**: No evidence of inclusion in this profile.

#### Procedure
1. Pack **c** (Birthday card) if `birthday` is true.
2. Pack **f** (Extra cushioning pad) if `courier` is true.
3. Pack **b** (Cookies) under unresolved conditions (e.g., `first_order` or `gift_wrap`).
4. Seal the box after packing required items (R06, step 4: sealing failed due to incomplete or incorrect contents).

#### Uncertainty
- **b (Cookies)**: Its inclusion may depend on `first_order` or `gift_wrap`, but this example does not confirm. Alternative: `b` might be an error (task failure suggests over/under-packing).
- **Missing items**: Task failure in R06 implies at least one required item was omitted or an unneeded item included (e.g., `d`, `e`, or `x`).

#### Cited Evidence
- R06: `birthday` = true, `courier` = true, `first_order` = true, `gift_wrap` = true.
- Items packed: `c`, `f`, `b` (rewards: 1 each), but task failed.
