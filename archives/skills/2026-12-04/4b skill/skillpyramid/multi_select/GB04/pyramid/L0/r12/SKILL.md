---
name: multi-select-gb04-r12
description: |
  Skill: Gift Packing for Courier Delivery (Non-Birthday, Non-Member, Non-First Order)
---

```markdown
### Skill: Gift Packing for Courier Delivery (Non-Birthday, Non-Member, Non-First Order)
**Applicability:**
- **a (Tea):** Always required  
- **b (Cookies):** Always required  
- **c (Birthday card):** Never required (birthday is false)  
- **d (Tasting sample):** Always required  
- **e (Decorative ribbon):** Always required  
- **f (Extra cushioning pad):** Never required (no evidence of cushioning need)  
- **x (Brand sticker):** Never required (no evidence of branding need)  
- **y (Coaster):** Always required  

**Packing Procedure:**  
1. Pack `a`, `b`, `d`, `e`, and `y` (required items).  
2. Avoid packing `c`, `f`, or `x` (unneeded items).  
3. Seal only after all required items are packed once.  

**Unresolved Uncertainty:**  
- **e (Decorative ribbon):** May be required for courier delivery, but no other trajectories confirm this.  
- **y (Coaster):** No explicit attribute links to its inclusion, but it is packed in this profile.  

**Evidence:**  
- Trajectory `R12` (profile: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`) includes `a`, `b`, `d`, `e`, `y` and excludes `c`, `f`, `x`.  
- The presence of `c` in the box caused `task_success=false`, indicating it is unneeded here.  
- No other trajectories are provided to confirm general rules for `e` or `y`.  
```
