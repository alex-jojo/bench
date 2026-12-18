---
name: multi-select-gb04-r05
description: |
  Gift Packing Skill for Profile-27 with base gift wrap requirements
---

## Gift Packing Skill for Profile-27

### Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Trajectory R05 (step 4) includes `c` in the sealed box when `birthday` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
  *Evidence*: Trajectory R05 (step 2) includes `f` in the sealed box when `courier` is true.  
- **a (Tea)**: Possibly required when `member` is true.  
  *Unresolved*: Trajectory R05 includes `a` when `member` is true, but no other examples confirm or refute this.  

### Packing & Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]  
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Pack `f` (Extra cushioning pad) if `courier` is true.  
4. Pack `a` (Tea) if `member` is true (untested hypothesis).  
5. Seal the box only after confirming all required items are included and no extras are present.  

### Unresolved Uncertainty
- **Items d, x, y**: No evidence confirms their inclusion conditions.  
- **a**: Its inclusion may depend on `member`, but alternative explanations (e.g., `first_order`) are not ruled out.  
- **Overlaps**: No evidence of items requiring more than two attributes (e.g., `member` and `courier` together).  

### Cited Observations
- R05: Sealed box contains `b`, `f`, `a`, `c` when `birthday`, `member`, `gift_wrap`, and `courier` are true.  
- No failed attempts in this trajectory to contrast against.
