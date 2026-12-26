---
name: multi-select-gb07-r03
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

#### Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
  *Observation*: In R03, `first_order` was true, and "a" was packed. No evidence rules it out.  
- **b (Cookies)**: Required if `first_order` is true.  
  *Observation*: In R03, `first_order` was true, and "b" was packed. No evidence rules it out.  
- **c (Birthday card)**: Required only if `gift_wrap` is true.  
  *Observation*: In R03, `gift_wrap` was false, and "c" was **not** packed. This rules out inclusion when `gift_wrap` is false.  
- **d (Tasting sample)**: Untested.  
  *Observation*: No episodes include or exclude "d" under the current conditions.  
- **e (Decorative ribbon)**: Required only if `gift_wrap` is true.  
  *Observation*: In R03, `gift_wrap` was false, and "e" was **not** packed. This rules out inclusion when `gift_wrap` is false.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
  *Observation*: In R03, `courier` was true, and "f" was packed. No evidence rules it out.  
- **x (Brand sticker)**: Untested.  
  *Observation*: No episodes include or exclude "x" under the current conditions.  
- **y (Coaster)**: Untested.  
  *Observation*: No episodes include or exclude "y" under the current conditions.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]  
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]  
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]  
4. Seal the box only after confirming all required items are included (no extras, no missing items).  

#### Unresolved Uncertainty
- **c** and **e** may require `gift_wrap` to be true, but this is untested. A future episode with `gift_wrap` = true could confirm.  
- **d**, **x**, and **y** have no established rules. Their inclusion depends on unobserved conditions.  
- **a** and **b** may always be required for `first_order`, but this is not confirmed by a single example.  

#### Cited Evidence
- **R03**: `first_order` = true, `courier` = true, `gift_wrap` = false. Box included **a**, **b**, **f**; excluded **c**, **e**, **d**, **x**, **y**.
