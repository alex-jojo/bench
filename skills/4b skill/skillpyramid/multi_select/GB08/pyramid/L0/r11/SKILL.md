---
name: multi-select-gb08-r11
description: |
  Skill: Gift Packing for Gift Wrap (True)
---

```markdown
### Skill: Gift Packing for Gift Wrap (True)
- **Applicability**: When `gift_wrap` is true, pack **a** (Tea), **b** (Cookies), and **e** (Decorative ribbon).  
- **Procedure**:  
  1. Use `pack("a")` for Tea.  
  2. Use `pack("b")` for Cookies.  
  3. Use `pack("e")` for Decorative ribbon.  
  4. Seal the box only after confirming exactly one unit of each required item.  

- **Unresolved Uncertainty**:  
  - **f** (Extra cushioning pad) is **not required** in this profile (gift_wrap: true). Packing it in R11 was an error (reward: 0), indicating it is untested and not required.  
  - **c** (Birthday card) and **d** (Tasting sample) are **not required** (birthday: false).  
  - **x** (Brand sticker) and **y** (Coaster) are **untested** and may depend on additional attributes not captured in this profile.  

- **Evidence**:  
  - In R11 (gift_wrap: true), packing **a**, **b**, and **e** earned rewards (1, 1, 1), confirming their inclusion.  
  - Packing **f** (reward: 0) and **c** (not packed) rules out their necessity in this profile.  
  - The sealed box in R11 contained **a**, **b**, **e**, and **f** (task_success: false), indicating **f** is untested and not required.  
```
