---
name: multi-select-gb02-r14
description: |
  Provisional Skill for Gift Packing
---

### Provisional Skill for Gift Packing

#### Item Inclusion Conditions (Based on R14)
- **c (Birthday card)**: Required when `birthday` is **true** (observed in R14).  
- **f (Extra cushioning pad)**: Required when `courier` is **true** (observed in R14).  
- **a (Tea), b (Cookies), d (Tasting sample)**: Included in this case, but no definitive attribute link is established. Possible dependencies on `first_order` (true here) or `member` (true here) remain untested.  

#### Packing Procedure
1. Pack **c** (Birthday card) if `birthday` is true.  
2. Pack **f** (Extra cushioning pad) if `courier` is true.  
3. Pack **a**, **b**, and **d** if `first_order` or `member` is true (untested; requires further validation).  
4. Seal the box once all required items are packed.  

#### Unresolved Uncertainty
- No evidence rules out or confirms the role of `gift_wrap` (false here) or `member`/`first_order` in including **a**, **b**, or **d**.  
- Alternative explanations (e.g., default inclusion for all first-time members) are preserved.  

#### Cited Trajectory
- **R14**: Confirmed inclusion of **c** (birthday=true), **f** (courier=true), and **a**, **b**, **d** (context: first_order=true, member=true). No conflicting data.
