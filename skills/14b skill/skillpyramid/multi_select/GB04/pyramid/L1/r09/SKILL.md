---
name: multi-select-gb04-r09
description: |
  Gift-Packing Skill (Profile-28) with delegated birthday card logic
---

### Gift-Packing Skill (Profile-28)

#### Item Inclusion Conditions
- **b (Cookies)**: Required when `gift_wrap` is true (observed in R09, step 2).  
- **f (Extra cushioning pad)**: Required when `courier` is true (observed in R09, step 3).  
- **a (Tea)**: Required for first_order customers (observed in R09, step 4).  
- **d (Tasting sample)**: **Unconfirmed**—packed in R09 but task failed, suggesting it may not be required.  
- **e (Decorative ribbon)**: **Unresolved**—not packed in R09 despite `gift_wrap` being true; could be required but untested.  
- **c (Birthday card)**: Conditionally included via [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: inclusion of item `c` (Birthday card)].

#### Procedure
1. Pack **b (Cookies)**, **f (Extra cushioning pad)**, and **a (Tea)** when `gift_wrap` is true, `courier` is true, and `first_order` is true.  
2. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: inclusion of item `c` (Birthday card)]  
3. **Do not** pack **d (Tasting sample)** unless confirmed by additional evidence.  
4. Seal the box after adding these items.  

#### Uncertainties
- **e (Decorative ribbon)**: The failure in R09 may indicate it is required for `gift_wrap` (as it was omitted), but this is unconfirmed due to lack of contrasting examples.  
- **d (Tasting sample)**: Its inclusion in R09 did not lead to success, but absence of other data prevents ruling it out entirely.  

**Cited Trajectory**: R09 (steps 2–5, outcome `task_success`: false).
