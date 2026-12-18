---
name: multi-select-gb07-r02
description: |
  Skill: Gift Box Packing Policy Based on Order Attributes
---

### Skill: Gift Box Packing Policy Based on Order Attributes

#### Applicability Rules
- **c (Birthday card)**: Required **if birthday is true** (R02: birthday = true, included).  
- **e (Decorative ribbon)**: Required **if gift_wrap is true** (R02: gift_wrap = true, included).  
- **d (Tasting sample)**: Required **if gift_wrap is true** (R02: gift_wrap = true, included).  
- **a (Tea)** and **b (Cookies)**: **Possibly required if member is true** (R02: member = true, included).  
- **f (Extra cushioning pad)**, **x (Brand sticker)**, **y (Coaster)**: **Not required in this case** (R02: excluded).  

#### Packing and Sealing Procedure
1. **Pack** items **c**, **e**, and **d** if **gift_wrap** is true.  
2. **Pack** **c** if **birthday** is true.  
3. **Pack** **a** and **b** if **member** is true (provisional, based on R02).  
4. **Seal** the box only after including exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **a** and **b** may depend on **member** (R02: member = true, included), but no other examples confirm this.  
- **f**, **x**, and **y** are excluded in R02, but their inclusion conditions remain undetermined.  
- The policy may require **a** and **b** regardless of attributes (e.g., as standard items), but this is unverified.  

#### Cited Evidence
- **R02**: Successful box includes **c**, **d**, **e**, **a**, **b** when **birthday = true**, **gift_wrap = true**, and **member = true**.  
- No failed attempts in this trajectory to compare discrepancies.  

This skill applies to the observed profile and may require refinement with additional data.
