---
name: multi-select-gb08-r09
description: |
  Skill: Gift Box Packing Rules
---

### Skill: Gift Box Packing Rules

**Applicability Rules:**
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In R09 (`birthday` = true), `c` was packed, but the task failed. A successful attempt with the same profile would require `c` to be included.  
- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  *Evidence:* In R09 (`gift_wrap` = true), `e` was packed. A failed task suggests `e` is necessary for gift wrapping.  
- **Item `x` (Brand sticker):** Required **if** `member` is true.  
  *Evidence:* In R09 (`member` = true), `x` was **not** packed. This untested possibility contradicts the observed failure, implying `x` might be required.  

**Packing & Sealing Procedure:**  
1. Pack `c` if `birthday` is true.  
2. Pack `e` if `gift_wrap` is true.  
3. Pack `x` if `member` is true.  
4. Seal only when the box contains exactly the required items (no extras, no omissions).  

**Unresolved Uncertainty:**  
- **Item `x`:** The failure in R09 (where `member` = true) may indicate `x` is required, but no other examples confirm this.  
- **Items `a`, `b`, `d`, `f`, `y`:** Not included in R09, but their inclusion in other profiles (e.g., `first_order` = true) could be required. Evidence is insufficient to determine their conditions.  

**Citations:**  
- R09: Task failure with `birthday` = true, `gift_wrap` = true, `member` = true, and missing `x`.  
- No successful attempts with identical profiles for comparison.
