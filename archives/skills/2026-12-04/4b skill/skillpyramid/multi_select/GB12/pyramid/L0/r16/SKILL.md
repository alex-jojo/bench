---
name: multi-select-gb12-r16
description: |
  Skill: Gift Box Packing Rules for Profile-21
---

```markdown
### Skill: Gift Box Packing Rules for Profile-21

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **a (Tea):** Required when `first_order` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **d (Tasting sample):** Required when `courier` is true.  
- **e (Decorative ribbon):** Not required in this profile.  
- **x (Brand sticker):** Not required in this profile.  
- **y (Coaster):** Not required in this profile.  

**Packing and Sealing Procedure:**
1. **Pack items** based on the following conditions:
   - If `birthday` is true, pack **c**.
   - If `first_order` is true, pack **a**.
   - If `courier` is true, pack **f** and **d**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- The inclusion of **e**, **x**, and **y** is not determined by the provided trajectory. These items may be required under other conditions not tested here.  
- The policy for **a** (Tea) is inferred from the first_order attribute, but this may not hold universally.  

**Key Evidence:**
- In **R16**, the sealed box lacked **c** (required for `birthday` = true), leading to a failed task. This confirms **c** is always required when `birthday` is true.  
- **a**, **f**, and **d** were packed, aligning with `first_order` and `courier` attributes, but no further evidence confirms their universal necessity.  

**Note:** This skill is specific to the profile with `birthday`=true, `member`=false, `first_order`=true, `gift_wrap`=false, and `courier`=true. Other profiles may require different rules.
```
