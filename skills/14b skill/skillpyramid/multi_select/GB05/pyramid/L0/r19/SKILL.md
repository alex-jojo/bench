---
name: multi-select-gb05-r19
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### Applicability Rules  
- **c (Birthday card)**: Always required when `birthday` is true.  
  - *Evidence*: Included in R19 (birthday: true) and rewarded (step 4).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  - *Evidence*: Included in R19 (gift_wrap: true) and rewarded (step 2).  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
  - *Evidence*: Included in R19 (gift_wrap: true) and rewarded (step 3).  
- **b (Cookies)**: Not required in R19 (birthday: true, gift_wrap: true).  
  - *Evidence*: Packed but no reward (step 1), and task failed.  
- **a (Tea)**: Not required in R19.  
  - *Evidence*: Packed but rewarded (step 6), yet task failed (suggests overpacking).  
- **d (Tasting sample)**: Possibly optional.  
  - *Evidence*: Packed (step 5) with 0 reward; unclear if required.  
- **x (Brand sticker), y (Coaster)**: No evidence of inclusion in R19.  

#### Packing Procedure  
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `e` (Decorative ribbon) and `f` (Extra cushioning pad) if `gift_wrap` is true.  
3. Avoid unneeded items like `b` (Cookies) and `a` (Tea) unless explicitly required by other attributes (not observed here).  
4. Seal only when the box contains exactly the required items.  

#### Unresolved Uncertainty  
- **d (Tasting sample)**: No clear rule for inclusion. May depend on unobserved attributes (e.g., `first_order` or `member`).  
- **a (Tea)**: Reward was given in R19, but task failed. Could indicate a conditional rule or a misstep in the example.  

#### Cited Trajectory  
- **R19**: Task failed due to inclusion of `b` and `a` (unneeded) despite correct inclusion of `c`, `e`, and `f`.  

---  
This skill is provisional and based on a single trajectory. Further data is needed to resolve ambiguities (e.g., role of `d`, `a`, and `b`).
