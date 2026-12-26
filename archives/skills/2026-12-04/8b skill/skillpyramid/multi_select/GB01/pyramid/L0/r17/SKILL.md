---
name: multi-select-gb01-r17
description: |
  Skill: Gift Box Packing Rules for Profile-25
---

### Skill: Gift Box Packing Rules for Profile-25

#### Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Trajectory R17 (step 1) includes `c` when `birthday` is true.  
  *Unresolved*: No conflicting data; this is the only example.  

- **Item e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R17 (step 5) includes `e` when `gift_wrap` is true.  
  *Unresolved*: Could also depend on `courier` or `first_order` (e.g., if `courier` requires ribbons).  

- **Item f (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R17 (step 2) includes `f` when `gift_wrap` is true.  
  *Unresolved*: Could also depend on `member` or `first_order`.  

- **Item b (Cookies)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R17 (step 3) includes `b` when `gift_wrap` is true.  
  *Unresolved*: Could also depend on `courier` or `first_order`.  

- **Item a (Tea)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R17 (step 4) includes `a` when `gift_wrap` is true.  
  *Unresolved*: Could also depend on `member` or `first_order`.  

- **Items d (Tasting sample), x (Brand sticker), y (Coaster)**: Not required in this profile.  
  *Evidence*: Trajectory R17 excludes these items despite `gift_wrap` being true.  
  *Unresolved*: Could be required under other attribute combinations (e.g., `member` = true).  

#### Packing and Sealing Procedure
1. **Pack items** in any order:  
   - `c` (Birthday card) if `birthday` is true.  
   - `e`, `f`, `b`, and `a` if `gift_wrap` is true.  
2. **Seal** the box **only** when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- The inclusion of `b`, `a`, `e`, and `f` could depend on combinations of `gift_wrap`, `courier`, or `first_order`, but no other trajectories are provided to confirm.  
- `d`, `x`, and `y` may be conditionally required in other profiles (e.g., `member` = true), but this is untested.  

#### Cited Evidence
- Trajectory R17: All required items are packed when `birthday` and `gift_wrap` are true.  
- No conflicting data in this single example.
