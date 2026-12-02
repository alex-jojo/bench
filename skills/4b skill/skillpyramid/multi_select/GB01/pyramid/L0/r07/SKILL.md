---
name: multi-select-gb01-r07
description: |
  Skill: Gift Box Packing for Order Attributes
---

```markdown
### Skill: Gift Box Packing for Order Attributes

#### Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **c (Birthday card)**: Excluded (birthday is false).  
- **d (Tasting sample)**: Unresolved (not included in successful box).  
- **x (Brand sticker)**: Unresolved (not included in successful box).  
- **y (Coaster)**: Unresolved (not included in successful box).  

#### Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, and `f` based on the above conditions.  
2. **Seal** the box once all required items are packed (no extra items).  

#### Unresolved Uncertainties
- **d (Tasting sample)**: Not included in the successful box, but `gift_wrap` is true. Could be optional or excluded due to other factors.  
- **x (Brand sticker)** and **y (Coaster)**: Not included in the successful box, but may be required under different conditions (e.g., `member` or `birthday`).  
- **a (Tea)**: Could also be required by `gift_wrap` (untested possibility).  

#### Evidence
- **R07**: Successful box includes `a`, `b`, `e`, `f` when `first_order` is true, `gift_wrap` is true, and `courier` is true.  
- **R07**: `c` (birthday card) is excluded (birthday is false).  
- **R07**: `d`, `x`, `y` are not included, but no evidence rules them out.  
```
