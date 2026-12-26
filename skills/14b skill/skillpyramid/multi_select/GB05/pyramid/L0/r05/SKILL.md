---
name: multi-select-gb05-r05
description: |
  Gift-Packing Skill for Profile-30
---

### Gift-Packing Skill for Profile-30

**Applicability Rules**  
- **Item `c` (Birthday card)**: Required **only when** `birthday` is **true**.  
  - *Observation*: In trajectory R05 (`birthday`=false), packing `c` earned **0 reward**, indicating it was unneeded. This rules out `c` being required when `birthday` is false.  
  - *Unresolved*: No evidence yet for conditions when `birthday`=true.  

- **Other items (`a`, `b`, `d`, `e`, `f`, `x`, `y`)**:  
  - **No definitive rules** derived from this single trajectory.  
  - *Example constraints*:  
    - `f` (Extra cushioning pad) was packed in R05 (`courier`=true). Might be courier-specific, but not confirmed.  
    - `e` (Decorative ribbon) was packed with `gift_wrap`=true, but task failure suggests other errors (e.g., `c`) may override this.  

**Packing Procedure**  
1. Pack required items based on order attributes (e.g., `gift_wrap`, `courier`, `member`, `first_order`).  
2. Avoid items explicitly ruled out by attributes (e.g., `c` when `birthday`=false).  
3. Seal the box **only** when all required items are present and no unneeded items are included.  

**Unresolved Uncertainties**  
- No evidence yet for conditions requiring `a`, `b`, `d`, `e`, `f`, `x`, or `y`.  
- The role of `gift_wrap`=true (e.g., whether `e` or `x`/`y` are mandatory) remains untested.  
- `first_order` and `member` attributes may influence item inclusion, but no examples confirm this.  

**Cited Trajectory**  
- R05: `birthday`=false, `member`=true, `first_order`=true, `gift_wrap`=true, `courier`=true.  
  - Incorrect inclusion of `c` (0 reward) caused task failure.
