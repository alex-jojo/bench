---
name: multi-select-gb06-r05
description: |
  Skill: Gift Box Packing Rules (Provisional) with Decorative Ribbon Rule
---

### Skill: Gift Box Packing Rules (Provisional)  
**Applicability and Conditions**  
- **Item `d` (Tasting sample)**: Required when `first_order` is true **and** `gift_wrap` is false.  
  - *Evidence*: In R05 (`first_order`: true, `gift_wrap`: false), `d` was packed.  
- **Item `b` (Cookies)**: Required when `member` is true **or** `first_order` is true.  
  - *Evidence*: In R05 (`member`: true, `first_order`: true), `b` was packed.  
- **Item `a` (Tea)**: Required when `first_order` is true **and** `member` is true.  
  - *Evidence*: In R05 (`first_order`: true, `member`: true), `a` was packed.  
- **Item `e` (Decorative ribbon)**: Included based on `gift_wrap` attribute (see reuse rule).  

**Procedure**  
1. Pack `d` if `first_order` is true and `gift_wrap` is false.  
2. Pack `b` if `member` is true or `first_order` is true.  
3. Pack `a` if both `first_order` and `member` are true.  
4. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: pack item e]  
5. Seal the box only after confirming all required items are included (no extras, no omissions).  

**Unresolved Uncertainty**  
- Conditions for `c` (Birthday card), `f` (Cushioning), `x` (Sticker), and `y` (Coaster) remain untested.  
- Could `member` status alone trigger `a` or `b` without `first_order`?  

**Citations**  
- R05: `first_order` = true, `member` = true, `gift_wrap` = false. Box contents: `d`, `b`, `a`.  
- No conflicting examples yet.
