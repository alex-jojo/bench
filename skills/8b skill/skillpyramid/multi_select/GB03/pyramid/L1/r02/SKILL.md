---
name: multi-select-gb03-r02
description: |
  Skill: Gift Box Packing Rules with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules with Conditional Item Inclusion

#### Applicability Entries
- **x (Brand sticker)**: Always included.  
  - Observed in all successful boxes (R02, R04, R05).  
  - No attribute dependency noted.  
- **c (Birthday card)**: Required if `birthday` is true.  
  - Included in R02 (birthday: false) → **untested possibility**.  
  - Excluded in R04 (birthday: false) → **evidence rules out inclusion** when `birthday` is false.  
- **b (Cookies)**: Required if `gift_wrap` is true.  
  - Included in R02 (gift_wrap: false) → **untested possibility**.  
  - Excluded in R04 (gift_wrap: false) → **evidence rules out inclusion** when `gift_wrap` is false.  
- **a (Tea)**: Required if `first_order` is true.  
  - Included in R02 (first_order: false) → **untested possibility**.  
  - Excluded in R04 (first_order: false) → **evidence rules out inclusion** when `first_order` is false.  

#### Packing and Sealing Procedure
1. **Always pack**: `x`.  
2. **Conditionally pack**:  
   ```text
   [reuse skill: conditional-include-e-f | when: gift_wrap or courier attributes are true | provides: e and f inclusion logic]
   ```  
   - `c` if `birthday` is true.  
   - `b` if `gift_wrap` is true.  
   - `a` if `first_order` is true.  
3. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Birthday card (c)**: Included in R02 (birthday: false) → **untested possibility**.  
- **Cookies (b)**: Included in R02 (gift_wrap: false) → **untested possibility**.  
- **Tea (a)**: Included in R02 (first_order: false) → **untested possibility**.  

#### Cited Evidence
- **R02**: Task success failed due to incorrect box (e.g., `c` included when `birthday` is false).  
- **R04**: Box excluded `c`, `b`, and `a` when `birthday`, `gift_wrap`, and `first_order` were false.  
- **R05**: Box excluded `d` and `y` (untested).  

#### Notes
- A single example cannot establish "always/never" rules for `c`, `b`, or `a`.  
- `d` (Tasting sample) and `y` (Coaster) are unresolved; no evidence confirms or denies their inclusion.
