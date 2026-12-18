---
name: multi-select-gb07-r16
description: |
  Skill: Gift Box Packing Rules
---

### Skill: Gift Box Packing Rules

**Applicability Rules:**
- **a (Tea):** Always required.
- **b (Cookies):** Always required.
- **c (Birthday card):** Required **if** `birthday` is true.
- **f (Extra cushioning pad):** Required **if** `courier` is true.
- **y (Coaster):** **Never** required.
- **e (Decorative ribbon), d (Tasting sample), x (Brand sticker):** No confirmed rules; unresolved.

**Packing & Sealing Procedure:**
1. Always pack **a** and **b**.
2. If `birthday` is true, pack **c**.
3. If `courier` is true, pack **f**.
4. Avoid packing **y**.
5. Seal only when the box contains exactly the required items (no extras, no omissions).

**Unresolved Uncertainty:**
- **e, d, x:** No evidence determines their inclusion conditions. They may depend on attributes not tested in this trajectory (e.g., `member`, `first_order`, `gift_wrap`).  
- **y:** Explicitly excluded by reward data (reward 0 for packing), but its inclusion in this attempt caused a failed task, confirming it is not required.

**Evidence Cited:**
- **Trajectory R16:** Packed **a**, **b**, **f** (rewarded), and **y** (unrewarded). Task failed due to **y** being included, confirming it is not required.  
- **Birthday condition:** `birthday` is true, but **c** was not packed, suggesting it may be required (but untested here).  
- **Courier condition:** `courier` is true, and **f** was packed, aligning with the rule.  

**Note:** This skill applies to the given profile (`birthday: true`, `courier: true`). Other profiles may require adjustments.
