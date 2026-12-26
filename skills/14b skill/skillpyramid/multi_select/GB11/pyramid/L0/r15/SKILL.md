---
name: multi-select-gb11-r15
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Item Inclusion Conditions (Based on R15, profile-25)
- **c (Birthday card)**: Required when `birthday` is **true**.  
  *(Observed in R15: birthday=true → c included.)*

- **e (Decorative ribbon)**: Required when `gift_wrap` is **true**.  
  *(Observed in R15: gift_wrap=true → e included.)*

- **a (Tea), b (Cookies)**: Provisional evidence suggests inclusion when `gift_wrap` is **true**, but this requires confirmation with additional examples.  
  *(Observed in R15: gift_wrap=true → a and b included.)*

- **f (Extra cushioning pad), d (Tasting sample), x (Brand sticker), y (Coaster)**: No evidence of inclusion in this profile.  
  *(Not present in R15's successful box.)*

#### Packing Procedure
1. Pack **b (Cookies)**, **a (Tea)**, **e (Decorative ribbon)**, and **c (Birthday card)** when `birthday` and `gift_wrap` are both **true**.  
2. Seal the box after all required items are added.  

#### Unresolved Uncertainty
- **a (Tea) and b (Cookies)**: Their inclusion may depend on other attributes (e.g., `courier` or `first_order`) or be part of a default set. Requires further data to confirm.  
- **f (Extra cushioning pad)**: Not included in R15 despite `courier`=true. Could be optional or governed by an untested condition.  

#### Notes
- This rule applies to **profile-25** (birthday=true, gift_wrap=true).  
- No evidence of interaction between `member`, `first_order`, or `courier` and item inclusion in this case.  
- Alternative explanations for a/b inclusion are preserved due to limited data.
