---
name: multi-select-gb05-r09
description: |
  Gift-Packing Skill for Profile-15
---

### Gift-Packing Skill for Profile-15

#### Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Present in R09 (birthday: true).  
- **e (Decorative ribbon)**: Likely required when `gift_wrap` is true.  
  *Evidence*: Present in R09 (gift_wrap: true).  
- **a (Tea), b (Cookies), d (Tasting sample)**: Observed in R09 but no definitive condition established.  
  *Uncertainty*: Could be tied to `first_order` (true in R09) or `member` (true in R09), but untested.  
- **x (Brand sticker), y (Coaster), f (Extra cushioning pad)**: Not present in R09.  
  *Uncertainty*: No evidence for inclusion or exclusion.  

#### Procedure
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
3. Pack `a`, `b`, and `d` if `first_order` or `member` is true (tentative).  
4. Seal the box when all required items are included.  

#### Unresolved Cases
- No data to confirm rules for `a`, `b`, `d`, `f`, `x`, or `y`.  
- Cannot distinguish between `first_order` and `member` as triggers for `a`, `b`, or `d`.  

*Cited Trajectory*: R09 (successful, birthday: true, gift_wrap: true).
