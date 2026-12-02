---
name: multi-select-gb06-r07
description: |
  Skill: Gift Box Packing Rules (Provisional)
---

### Skill: Gift Box Packing Rules (Provisional)

#### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: In R07, `birthday` was true, and `c` was included in the sealed box.  
- **e (Decorative ribbon)**: [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e inclusion | provides: gift_wrap condition check]  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
  *Evidence*: In R07, `courier` was true, and `f` was included.  
- **a (Tea)**: Possibly required **if** `gift_wrap` is true (untested).  
  *Evidence*: In R07, `gift_wrap` was true, and `a` was included, but no other examples confirm this.  
- **b (Cookies)**: Possibly required **if** `gift_wrap` is true (untested).  
  *Evidence*: In R07, `gift_wrap` was true, and `b` was included, but no other examples confirm this.  
- **d (Tasting sample)**: Not included in R07; no evidence for inclusion.  
- **x (Brand sticker)**: Not included in R07; no evidence for inclusion.  
- **y (Coaster)**: Not included in R07; no evidence for inclusion.  

#### Packing & Sealing Procedure
1. Pack **c** if `birthday` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: packing e | provides: gift_wrap condition check]  
3. Pack **f** if `courier` is true.  
4. Pack **a** and **b** if `gift_wrap` is true (untested hypothesis).  
5. Seal the box only after confirming it contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainties
- **a** and **b** may depend on `gift_wrap` (or other attributes), but this requires further testing.  
- **d**, **x**, and **y** could be required under different conditions (e.g., `member` or `first_order`), but no evidence exists in R07.  
- A single example cannot confirm "always" or "never" rules for any item.  

#### Cited Evidence
- **R07**: `birthday`/`gift_wrap`/`courier` were true, and items **c**, **e**, **f**, **a**, and **b** were included.  
- **R07**: Items **d**, **x**, and **y** were excluded, but their conditions remain untested.
