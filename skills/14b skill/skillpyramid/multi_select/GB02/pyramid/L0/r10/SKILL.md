---
name: multi-select-gb02-r10
description: |
  Provisional Skill for Gift Box Packing (Profile-21)
---

### Provisional Skill for Gift Box Packing (Profile-21)

#### **Item Inclusion Conditions**
- **a (Tea)**: Required when `first_order` is true (observed in R10, step 2).  
- **b (Cookies)**: Required when `first_order` is true (observed in R10, step 1).  
- **f (Extra cushioning pad)**: Required when `courier` is true (observed in R10, step 4).  
- **y (Coaster)**: **Never required** (R10, step 3: first pack of y earned 0 reward).  
- **c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker)**: **Unresolved** (no evidence in R10; no data on their inclusion/exclusion).  

#### **Procedure**
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.  
2. Pack **f (Extra cushioning pad)** if `courier` is true.  
3. **Do not pack y (Coaster)**.  
4. Seal the box only when it contains exactly one unit of each required item (a, b, f) and no others.  

#### **Uncertainties**
- **Birthday card (c)**: Not included in R10 despite `birthday` being true. No evidence confirms whether it is required for birthdays or if gift_wrap (false here) affects its inclusion.  
- **Other items (d, e, x)**: No observed conditions or rewards to determine their inclusion rules.  

#### **Constraints from R10**
- Including **y (Coaster)** in the box caused the task to fail (R10, outcome: `task_success` false), confirming it is **never required**.  
- The successful inclusion of **a, b, f** (rewarded steps) suggests they are required under the observed conditions (`first_order` true, `courier` true).  

#### **Unresolved Alternatives**
- Could **c (Birthday card)** be required only when `gift_wrap` is true? (Not tested here.)  
- Could **d (Tasting sample)** or **x (Brand sticker)** be conditionally required for `member` or `birthday`? (No data.)  

---  
**Cited Trajectory**: R10 (steps 1–5, outcome).
