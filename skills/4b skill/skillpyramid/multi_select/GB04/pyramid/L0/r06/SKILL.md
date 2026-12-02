---
name: multi-select-gb04-r06
description: |
  Gift Packing Skill for Profile-29
---

```markdown
# Gift Packing Skill for Profile-29

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing & Sealing Procedure
1. **Pack** `b` (Cookies) if `first_order` is true.  
2. **Pack** `c` (Birthday card) if `birthday` is true.  
3. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
4. **Pack** `f` (Extra cushioning pad) if `courier` is true.  
5. **Seal** when the box contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **e (Ribbon)**: In the recorded attempt (R06), the box lacked `e` despite `gift_wrap` being true, leading to `task_success: false`. This suggests `e` is required, but the episode’s failure may also involve other untested factors (e.g., missing `e` in a successful case).  
- **f (Cushioning)**: The recorded attempt included `f`, which was rewarded, but `f` is not explicitly tied to `courier` in the policy. Further evidence is needed to confirm its inclusion condition.  
```
