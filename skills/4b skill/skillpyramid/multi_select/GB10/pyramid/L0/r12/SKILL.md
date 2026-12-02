---
name: multi-select-gb10-r12
description: |
  Skill: Gift Packing for Courier Delivery (Courier: true, Birthday: false, Gift Wrap: false)
---

```markdown
### Skill: Gift Packing for Courier Delivery (Courier: true, Birthday: false, Gift Wrap: false)
- **a (Tea)**: Required when `courier` is true.  
- **b (Cookies)**: Required when `courier` is true and `first_order` is false.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Not required (birthday is false).  
- **e (Decorative ribbon)**: Not required (gift_wrap is false).  
- **x (Brand sticker)**: Not required (member is false).  
- **y (Coaster)**: Not required (gift_wrap is false).  

**Packing and Sealing Procedure**:  
1. Pack `a`, `b`, and `f` if `courier` is true and `first_order` is false.  
2. Seal the box only when it contains exactly one unit of each required item.  

**Unresolved Uncertainty**:  
- The inclusion of `b` (Cookies) depends on `first_order` being false, but this rule is untested in other scenarios.  
- The policy for `x` (Brand sticker) and `y` (Coaster) remains unconfirmed, as their inclusion is not dictated by the given example.  
- The requirement for `a` and `f` is based on `courier` being true, but no other trajectories confirm this rule.  
```
