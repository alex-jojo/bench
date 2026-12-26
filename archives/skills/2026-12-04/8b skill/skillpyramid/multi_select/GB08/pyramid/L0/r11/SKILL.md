---
name: multi-select-gb08-r11
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

**Applicability Rules:**
- **Item a (Tea):** Required if `member` is true.  
  - *Evidence:* In R11, `member` was true, and `a` was packed (rewarded).  
  - *Unresolved:* No other examples confirm or refute this rule.  
- **Item b (Cookies):** Required if `first_order` is true.  
  - *Evidence:* In R11, `first_order` was true, and `b` was packed (rewarded).  
  - *Unresolved:* No other examples confirm or refute this rule.  
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true.  
  - *Evidence:* In R11, `gift_wrap` was true, and `e` was packed (rewarded).  
  - *Unresolved:* No other examples confirm or refute this rule.  
- **Item f (Extra cushioning pad):** Not required when `courier` is false.  
  - *Evidence:* In R11, `courier` was false, but `f` was packed (no reward).  
  - *Untested Possibility:* Could be required for other conditions (e.g., fragile items, but no data).  
- **Items c (Birthday card), d (Tasting sample), x (Brand sticker), y (Coaster):** No clear rules derived from R11.  
  - *Evidence:* Not included in R11’s final box, but absence does not confirm exclusion.  
  - *Unresolved:* Could depend on unobserved attributes or combinations.  

**Packing & Sealing Procedure:**  
1. Pack `a` if `member` is true.  
2. Pack `b` if `first_order` is true.  
3. Pack `e` if `gift_wrap` is true.  
4. Avoid packing `f` when `courier` is false (as in R11).  
5. Seal only when the box contains exactly the required items (no extras).  

**Unresolved Uncertainty:**  
- The inclusion of `f` in R11’s box (despite `courier` being false) suggests an untested possibility that `f` might be required under other conditions (e.g., `first_order` or `member`).  
- The absence of `c`, `d`, `x`, and `y` in R11’s box does not rule out their inclusion in other profiles.  
- The task failure in R11 (task_success: false) implies the box may have missed required items, but the exact missing items cannot be determined from this single example.  

**Cited Evidence:**  
- R11: `member` (true), `first_order` (true), `gift_wrap` (true), `courier` (false).  
- Final box: `a`, `b`, `e`, `f` (rewarded for `a`, `b`, `e`; no reward for `f`).
