---
name: multi-select-gb08-r05
description: |
  Skill: Gift Box Packing for Birthday Orders
---

### Skill: Gift Box Packing for Birthday Orders

#### Applicability Rules
- **a (Tea):** Required when `birthday` is true.
- **b (Cookies):** Required when `birthday` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Not required in this case (no attribute triggers it).
- **e (Decorative ribbon):** Not required in this case (no attribute triggers it).
- **f (Extra cushioning pad):** Not required in this case (no attribute triggers it).
- **y (Coaster):** Not required when `gift_wrap` is false.

#### Packing and Sealing Procedure
1. **Check `birthday` attribute:** If true, include **a**, **b**, and **c**.
2. **Avoid including** **d**, **e**, **f**, or **y** unless explicitly required by other attributes (not observed here).
3. **Seal** only when the box contains exactly the required items (a, b, c) and no others.

#### Unresolved Uncertainty
- The recorded attempt (R05) failed because **c (Birthday card)** was omitted, despite `birthday` being true. This confirms **c** is required for `birthday` = true, but no other trajectories are available to validate this rule further. 
- **y (Coaster)** was included in R05 but not rewarded, suggesting it is not required when `gift_wrap` = false. However, this may depend on other attributes not observed here. 

#### Evidence
- **R05, step 5:** `pack(b)` earned 1 reward, confirming **b** is required when `birthday` = true.
- **R05, step 1:** `pack(a)` earned 1 reward, confirming **a** is required when `birthday` = true.
- **R05, step 6:** `pack(f)` earned 0 reward, confirming **f** is not required when `gift_wrap` = false.
- **R05, final box:** Missing **c**, leading to `task_success` = false, confirming **c** is required for `birthday` = true. 

This skill applies only to orders with `birthday` = true and `gift_wrap` = false. Alternative explanations for **y**’s inclusion remain untested.
