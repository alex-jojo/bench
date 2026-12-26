---
name: multi-select-gb11-r17
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Inclusion Conditions
- **Item `c` (Birthday card)**: Required when `birthday` is true. Observed in R17 where `birthday: true` and included in the box.  
- **Items `a` (Tea) and `b` (Cookies)**: Possibly standard inclusions (no explicit attribute trigger identified). Observed in R17 but untested for exclusion.  
- **Item `d` (Tasting sample)**: **Not required** under the observed conditions (`birthday: true`, `gift_wrap: false`, etc.). Packing `d` in R17 earned 0 reward, and the task failed, suggesting it was unneeded.  
- **Items `e`, `f`, `x`, `y`**: No evidence of inclusion or exclusion in this profile.  

#### Procedure
1. Pack `c` (Birthday card) if `birthday: true`.  
2. Pack `a` (Tea) and `b` (Cookies) as standard items (untested if conditional).  
3. **Avoid** packing `d` (Tasting sample) unless additional attributes (e.g., `gift_wrap: true`) are confirmed.  
4. Seal only when the box contains exactly one unit of required items and no extras.  

#### Uncertainty
- **Unresolved**: Whether `a` and `b` are always required or conditional on other attributes (e.g., `first_order`, `member`).  
- **Untested possibility**: `d` might be required under different attribute combinations (e.g., `courier: true`).  

#### Cited Evidence
- **R17**: Task failed with `d` included, earning 0 reward for that step. The box contained `a`, `b`, `c`, `d` but was invalid.  

---  
This skill is provisional and must be validated against additional trajectories.
