---
name: multi-select-gb01-r02
description: |
  Skill: Gift Packing for Birthday Orders with First-Time Purchases
---

```markdown
### Skill: Gift Packing for Birthday Orders with First-Time Purchases

**Applicability:**
- **a (Tea):** Required when `first_order` is true.  
- **b (Cookies):** Required when `first_order` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **f (Extra cushioning pad):** Required when `first_order` is true.  
- **d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster):** Not required based on the observed conditions.  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, `c`, and `f` if the order has `birthday: true` and `first_order: true`.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- **e (Decorative ribbon):** Not included in the observed successful box, but may be required under untested conditions (e.g., `birthday` and `courier` true).  
- **x (Brand sticker):** Not included in the observed successful box, but may be required for courier deliveries (`courier: true`) when untested.  

**Evidence:**  
- Trajectory `R02` confirms `c`, `b`, `f`, and `a` are packed when `birthday: true` and `first_order: true`.  
- Items `d`, `e`, `x`, and `y` are not included in the sealed box, ruling out their inclusion under these conditions.  
```
