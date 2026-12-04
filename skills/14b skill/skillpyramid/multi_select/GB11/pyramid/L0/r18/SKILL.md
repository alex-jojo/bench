---
name: multi-select-gb11-r18
description: |
  Gift Packing Skill for Profile-17
---

### Gift Packing Skill for Profile-17

**Applicability Rules**  
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Included in R18 (birthday=true) and rewarded (step 2).  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
  *Evidence*: Included in R18 (courier=true) and rewarded (step 1).  
- **a (Tea)**: Not required when `birthday=true` and `courier=true`.  
  *Evidence*: Unrewarded in R18 (step 3), leading to task failure.  

**Packing and Sealing Procedure**  
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Do not pack `a` (Tea) under the observed conditions.  
4. Seal the box only when exactly one unit of required items is present.  

**Unresolved Uncertainty**  
- **a (Tea)**: May be required under other attribute combinations (e.g., `first_order=true` or `member=true`).  
- **Other items** (b, d, e, x, y): No evidence for inclusion or exclusion in this profile.  

**Cited Trajectory**  
- R18: Task failed due to inclusion of unneeded `a` (Tea) despite correct `c` and `f`.  

*Note: This skill applies only to the observed conditions in R18. Further data is needed to generalize rules across all attributes.*
