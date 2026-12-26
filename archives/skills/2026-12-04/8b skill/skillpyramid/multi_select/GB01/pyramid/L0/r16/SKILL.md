---
name: multi-select-gb01-r16
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item d (Tasting sample)**: Required if `gift_wrap` is true.  
  *Observation R16: Included in a successful box when `gift_wrap` is true.*  
- **Item b (Cookies)**: Required if `gift_wrap` is true.  
  *Observation R16: Included in a successful box when `gift_wrap` is true.*  
- **Item a (Tea)**: Required if `gift_wrap` is true.  
  *Observation R16: Included in a successful box when `gift_wrap` is true.*  
- **Item e (Decorative ribbon)**: Required if `gift_wrap` is true.  
  *Observation R16: Included in a successful box when `gift_wrap` is true.*  
- **Item c (Birthday card)**: Required if `birthday` is true.  
  *Observation R16: Excluded when `birthday` is false.*  
- **Item f (Extra cushioning pad)**: Untested possibility.  
  *Observation R16: Not included; could depend on `courier` or other attributes.*  
- **Item x (Brand sticker)**: Untested possibility.  
  *Observation R16: Not included; could depend on `member` or other attributes.*  
- **Item y (Coaster)**: Untested possibility.  
  *Observation R16: Not included; could depend on `first_order` or other attributes.*  

#### Packing and Sealing Procedure
1. **Pack items** based on the order attributes:  
   - If `gift_wrap` is true, include `d`, `b`, `a`, and `e`.  
   - If `birthday` is true, include `c`.  
2. **Seal** the box only after confirming all required items are included and no unneeded items are present.  

#### Unresolved Uncertainty
- **Items f, x, y**: No evidence confirms their inclusion conditions. They may depend on attributes like `courier`, `member`, or `first_order`, but this requires further testing.  
- **Overlaps**: Rules for `d`, `b`, `a`, and `e` are based on a single example (R16). They may not apply universally if other profiles (e.g., `gift_wrap` true but `first_order` false) yield different results.  

#### Cited Evidence
- **R16**: Successful box includes `d`, `b`, `a`, `e` when `gift_wrap` is true and `birthday` is false.  
- **Excluded items**: `c`, `f`, `x`, `y` are not included in this case, but their conditions remain untested.  

This skill is provisional and must be validated against additional trajectories to resolve ambiguities.
