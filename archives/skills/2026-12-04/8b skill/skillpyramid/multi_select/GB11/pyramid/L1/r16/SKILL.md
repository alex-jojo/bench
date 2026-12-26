---
name: multi-select-gb11-r16
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes

**Applicability Rules:**
- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  - *Evidence:* In trajectory R16, `gift_wrap` was true, and `e` was included in the sealed box.  

- **Items `a` (Tea), `b` (Cookies), and `d` (Tasting sample):** Required **if** `gift_wrap` is true.  
  - *Evidence:* All three were included in R16 when `gift_wrap` was true.  

- **Item `c` (Birthday card):** Explicitly excluded despite `birthday` being true.  
  - *Evidence:* `c` was excluded from the sealed box in R16, even though `birthday` was true.  

- **Item `f` (Extra cushioning pad):** Explicitly excluded despite `courier` being false.  
  - *Evidence:* `f` was excluded when `courier` was false.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: e, x]  
2. If `gift_wrap` is true, pack `a`, `b`, and `d`.  
3. Explicitly exclude `c` (Birthday card) regardless of `birthday` status.  
4. Explicitly exclude `f` (Extra cushioning pad) if `courier` is false.  
5. Seal the box only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The exclusion of `c` in R16 may depend on untested rules (e.g., `member` status or `first_order`).  
- No data confirms whether `f` is required when `courier` is true.  

**Cited Evidence:**  
- Trajectory R16: `gift_wrap` = true, `birthday` = true, `member` = true, `first_order` = true, `courier` = false.  
- Sealed box contained `a`, `b`, `d`, and `e`.
