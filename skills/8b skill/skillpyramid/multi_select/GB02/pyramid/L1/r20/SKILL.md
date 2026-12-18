---
name: multi-select-gb02-r20
description: |
  Skill: Gift Box Packing Rules for Profile-25 with Conditional Item Inclusion Overrides
---

### Skill: Gift Box Packing Rules for Profile-25 with Conditional Item Inclusion Overrides

#### Applicability Rules
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In trajectory R20, `gift_wrap` is true, and e is included in the successful box.  
- **f (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In R20, `gift_wrap` is true, and f is included in the successful box.  
- **c (Birthday card)**: **Excluded** when `gift_wrap` is true, even if `birthday` is true.  
  *Evidence*: In R20, `gift_wrap` is true, but c is absent from the successful box.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: base conditional item inclusion]  
2. **Check** if `gift_wrap` is true. If yes, **remove** `c` (Birthday card) from the box.  
3. **Seal** the box **only** when the box contains exactly the required items (no extra or missing items).  

#### Cited Evidence
- **Trajectory R20**:  
  - `gift_wrap` = true, `birthday` = true, `member` = false, `first_order` = false, `courier` = true.  
  - Successful box includes `a`, `b`, `e`, `f` but excludes `c`.  
  - `e` and `f` are rewarded (step rewards = 1), while `c` is not included.
