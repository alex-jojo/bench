---
name: multi-select-gb11-r06
description: |
  Skill: Gift Box Packing Policy for Profile-02
---

```markdown
### Skill: Gift Box Packing Policy for Profile-02

**Applicability:**
- **a (Tea):** Required when `member` is true (current case) and `first_order` is false.  
- **b (Cookies):** Required when `member` is true (current case) and `first_order` is false.  
- **d (Tasting sample):** Required when `gift_wrap` is false (current case) and `courier` is false.  
- **e (Decorative ribbon):** Required when `gift_wrap` is false (current case) and `birthday` is false.  
- **c (Birthday card):** **Not required** (birthday is false, ruled out by order attributes).  
- **f (Extra cushioning pad):** **Unresolved** (no evidence in this trajectory to confirm or deny).  
- **x (Brand sticker):** **Unresolved** (no evidence in this trajectory to confirm or deny).  
- **y (Coaster):** **Unresolved** (no evidence in this trajectory to confirm or deny).  

**Packing and Sealing Procedure:**  
1. Pack `a`, `b`, `d`, and `e` based on `member` and `gift_wrap` attributes.  
2. Seal only after confirming the box contains exactly one unit of each required item.  

**Unresolved Uncertainty:**  
- `f`, `x`, and `y` may be required under different conditions not observed in this trajectory.  
- The failure in this episode (task_success: false) suggests additional required items not included, but their identity remains unconfirmed.  
```
