---
name: multi-select-gb11-r03
description: |
  Gift-Packing Skill (Instance-specific)
---

### Gift-Packing Skill (Instance-specific)

#### Applicability Rules  
- **`c` (Birthday card)**: Required if `birthday` is true.  
  - *Evidence*: In R03, `birthday` is true, and `c` was packed (rewarded 1).  
- **`e` (Decorative ribbon)**: Required if `gift_wrap` is true.  
  - *Evidence*: In R03, `gift_wrap` is true, and `e` was packed (rewarded 1).  
- **`y` (Coaster)**: Not required.  
  - *Evidence*: In R03, `y` was packed but earned 0 reward, indicating it was unneeded.  
- **`d` (Tasting sample)**, **`a` (Tea)**, **`b` (Cookies)**: No clear rule established.  
  - *Observation*: In R03, these were packed and rewarded (1 point), but their inclusion may depend on other attributes (e.g., `member`, `first_order`) not tested here.  
- **`f` (Extra cushioning pad)**: Possibly required for `courier` delivery.  
  - *Unresolved*: In R03, `courier` is true, but `f` was not packed. Task failure may stem from missing `f` or including `y`.  

#### Packing and Sealing Procedure  
1. Pack **`c`** if `birthday` is true.  
2. Pack **`e`** if `gift_wrap` is true.  
3. Avoid packing **`y`** (coaster) unless further evidence confirms its necessity.  
4. If `courier` is true, pack **`f`** (extra cushioning pad).  
5. Seal only when the box contains exactly one unit of all required items and no unneeded items.  

#### Uncertainties  
- The inclusion of **`d`**, **`a`**, and **`b`** is unresolved. Their presence in R03 (rewarded) may indicate they are required under specific conditions (e.g., `member`, `first_order`), but no other trajectories are available to confirm.  
- The task failure in R03 could be due to missing **`f`** (courier delivery) or including **`y`** (unneeded item). Both possibilities remain untested.  

#### Cited Trajectory  
- **R03**: `birthday`=true, `gift_wrap`=true, `courier`=true. Box included `c`, `e`, `d`, `a`, `b`, `y` (task failed).
