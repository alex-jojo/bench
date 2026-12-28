---
name: multi-select-gb05-r05
description: |
  Skill: Gift Box Packing Based on Order Attributes
---

```markdown
### Skill: Gift Box Packing Based on Order Attributes

**Applicability:**
- **a (Tea)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Required only when `birthday` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Unresolved — may be required when `member` is true, but evidence from this trajectory does not confirm this.  
- **y (Coaster)**: Never required.  

**Packing and Sealing Procedure:**  
1. **Pack** items based on the order attributes:  
   - If `gift_wrap` is true, include `a`, `b`, `d`, `e`.  
   - If `courier` is true, include `f`.  
   - If `birthday` is true, include `c`.  
   - If `member` is true, include `x` (unconfirmed).  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainty:**  
- The inclusion of `x (Brand sticker)` when `member` is true is untested. This trajectory does not provide evidence for its necessity.  
- The presence of `c (Birthday card)` in a `birthday: false` order (as in this trajectory) is explicitly ruled out, confirming it is only required when `birthday` is true.  

**Evidence Cited:**  
- Trajectory `R05` shows that `c` was incorrectly included in a `birthday: false` order, leading to a failed task. This confirms `c` is only required when `birthday` is true.  
- The box in `R05` included `a`, `b`, `d`, `e`, `f`, and `c`, but `c` was unneeded, highlighting that `c` is not required when `birthday` is false.  
- No evidence in this trajectory confirms `x` as required when `member` is true.  
```
