---
name: multi-select-gb08-r04
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### Item Inclusion Conditions
- **`d` (Tasting sample)**: Included in this case (courier: true, gift_wrap: false). No conflicting constraints observed.  
- **`a` (Tea)**: Included in this case. No explicit exclusion conditions identified.  
- **`f` (Extra cushioning pad)**: [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f (Extra cushioning pad)]  
- **`b` (Cookies)**: Included in this case. No explicit exclusion conditions identified.  
- **`c` (Birthday card)**: Not included (birthday: false). Excluded when **`birthday` is false**.  
- **`e` (Decorative ribbon)**: Not included (gift_wrap: false). Possibly excluded when **`gift_wrap` is false**.  
- **`x` (Brand sticker)**, **`y` (Coaster)**: Not included. No conditions identified for their inclusion.  

#### Packing Procedure
1. Pack **`d`**, **`a`**, **`b`**, and invoke [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f (Extra cushioning pad)] if **`courier` is true** (as in R04).  
2. Exclude **`c`** if **`birthday` is false**.  
3. Exclude **`e`**, **`x`**, and **`y`** if **`gift_wrap` is false**.  
4. Seal the box only when all required items are present and no unneeded items are added.  

#### Unresolved Uncertainty
- **`a`**, **`b`**, and **`d`** may be required by default or under other untested conditions (e.g., `member`, `first_order`).  
- No evidence rules out **`e`**, **`x`**, or **`y`** in scenarios where **`gift_wrap` is true** or other attributes vary.  

#### Cited Evidence
- **R04**: Successful box includes `d`, `a`, `f`, `b` (courier: true). Excludes `c`, `e`, `x`, `y` (birthday: false, gift_wrap: false).
