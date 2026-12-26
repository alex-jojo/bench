---
name: multi-select-gb12-r07
description: |
  Gift Box Packing Rules for First-Time Orders with Conditional Inclusion
---

### Skill: Gift Box Packing Rules for First-Time Orders with Conditional Inclusion

#### Applicability Rules
- **Item `a` (Tea)**: Required **if** `first_order` is true **and** `member` is true.  
  *Evidence*: Packed in R07 (rewarded 1) for `first_order` = true and `member` = true.  
- **Item `b` (Cookies)**: Required **if** `first_order` is true **and** `member` is true.  
  *Evidence*: Packed in R07 (rewarded 1) for `first_order` = true and `member` = true.  
- **Item `d` (Tasting sample)**: Required **if** `first_order` is true.  
  *Evidence*: Packed in R07 (rewarded 1) for `first_order` = true.  
- **Item `x` (Brand sticker)**: **Excluded** when `gift_wrap` is false (as in R07).  
  *Evidence*: Packed in R07 (rewarded 0) for `gift_wrap` = false, leading to task failure.  
- **Items `c` (Birthday card), `e` (Ribbon), `f` (Cushioning), `y` (Coaster)**: **Unresolved**.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `first_order` is true | provides: core item inclusion rules]  
2. If `gift_wrap` is false, explicitly exclude item `x` (brand sticker) to avoid unintended inclusion.  
3. Seal the box **only** after confirming the box contains exactly `a`, `b`, `d` (no extras).  

#### Unresolved Cases
- **Item `x`**: May be required under other conditions (e.g., `member` = true or `courier` = true), but this is untested.  
- **Items `c`, `e`, `f`, `y`**: No historical data to determine inclusion rules.  

#### Cited Evidence
- **R07**: Task failure due to inclusion of `x` (reward 0) when `gift_wrap` = false.  
- **R07**: Successful packing of `a`, `b`, `d` (reward 1) for `first_order` = true and `member` = true.
