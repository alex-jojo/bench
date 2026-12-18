---
name: multi-select-gb08-r04
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **d (Tasting sample)**: Required **if courier is true** (confirmed in R04, where courier is true and d is included).  
- **f (Extra cushioning pad)**: Required **if courier is true** (confirmed in R04, same as d).  
- **c (Birthday card)**: Required **if birthday is true** (excluded in R04, where birthday is false).  
- **e (Decorative ribbon)**: Required **if gift_wrap is true** (excluded in R04, where gift_wrap is false).  
- **a (Tea)**: Included in R04 when **member is true** (customer is a member). However, this may not be a universal rule, as no other examples confirm or refute it.  
- **b (Cookies)**: Included in R04 when **member is true** (same as a). Similar uncertainty applies here.  

#### Packing and Sealing Procedure
1. **Pack items** based on the following conditions:  
   - **d** and **f** if **courier is true**.  
   - **c** if **birthday is true**.  
   - **e** if **gift_wrap is true**.  
   - **a** and **b** may be included when **member is true** (observed in R04).  
2. **Seal** the box only after confirming the box contains exactly the required items (no extra or missing units).  

#### Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion in R04 aligns with **member = true**, but no other examples confirm this. They could also depend on **first_order** or other untested factors.  
- **a** and **b** might be included **regardless of attributes**, but this is not supported by evidence.  
- **x (Brand sticker)** and **y (Coaster)**: Not included in R04, but no rules exclude them. Their inclusion may depend on unobserved conditions.  

#### Cited Evidence
- **R04**: The box includes **d, a, f, b** when **courier = true**, **member = true**, **birthday = false**, **gift_wrap = false**.  
- **Excluded items**: **c, e, x, y** align with **birthday = false**, **gift_wrap = false**, and no observed rules.  

This skill applies to the observed conditions in R04 but cannot generalize to all scenarios without further data.
