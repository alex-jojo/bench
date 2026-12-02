---
name: multi-select-gb01-r13
description: |
  Gift Box Packing Skill
---

```markdown
## Gift Box Packing Skill

### Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `member` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **y (Coaster)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: Not required in this profile (gift_wrap: true, courier: true, first_order: true, member: true, birthday: false).  

### Packing & Sealing Procedure
1. Pack **b (Cookies)** if `member` is true.  
2. Pack **d (Tasting sample)** if `gift_wrap` is true.  
3. Pack **e (Decorative ribbon)** if `gift_wrap` is true.  
4. Pack **f (Extra cushioning pad)** if `courier` is true.  
5. Pack **a (Tea)** if `first_order` is true.  
6. Pack **y (Coaster)** if `gift_wrap` is true.  
7. Seal the box only after confirming all required items are included.  

### Unresolved Uncertainty
- **x (Brand sticker)**: The reward for packing `x` in this case was 0, indicating it is not required for the observed profile. However, its inclusion may depend on other unobserved conditions (e.g., `member` or `courier`).  
- **y (Coaster)**: The failure in this attempt (task_success: false) may be due to missing `y`, but this is not confirmed without additional examples.  

### Cited Evidence
- **R13**: The final box lacked `y` (Coaster) despite `gift_wrap` being true, suggesting it may be required for this profile. The reward for `x` (0) confirms it is not required here.  
```
