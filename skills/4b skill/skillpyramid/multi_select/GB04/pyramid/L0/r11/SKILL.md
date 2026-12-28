---
name: multi-select-gb04-r11
description: |
  Skill: Gift Packing for Profile with `member=true`, `first_order=true`, `courier=true`
---

```markdown
### Skill: Gift Packing for Profile with `member=true`, `first_order=true`, `courier=true`

#### Applicability:
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `member` is true.  
- **d (Tasting sample)**: Required if `courier` is true.  
- **c (Birthday card)**: Not required (birthday is false).  
- **e (Decorative ribbon)**: Not required (no attribute triggers it in this profile).  
- **f (Extra cushioning pad)**: Not required (no attribute triggers it in this profile).  
- **x (Brand sticker)**: Not required (no attribute triggers it in this profile).  
- **y (Coaster)**: Not required (no attribute triggers it in this profile).  

#### Packing and Sealing Procedure:
1. **Pack** items `a`, `b`, and `d` based on their respective attributes.  
2. **Seal** the box once all required items are packed (no extra items added).  

#### Unresolved Uncertainty:
- **e (Decorative ribbon)**: May be required in other profiles with `birthday=true` or `gift_wrap=true`, but not tested here.  
- **f (Extra cushioning pad)**: Could depend on `gift_wrap` or `courier`, but no evidence in this profile.  
- **x (Brand sticker)**: May be required for `member=true` or `first_order=true`, but not confirmed.  

#### Evidence:
- **R11**: Successful packing of `a`, `b`, and `d` under `member=true`, `first_order=true`, `courier=true`.  
- **R11**: Sealing confirmed after three required items, with no extra steps.  
```
