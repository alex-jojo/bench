---
name: multi-select-gb08-r06
description: |
  Skill: Gift Box Packing Policy
---

### Skill: Gift Box Packing Policy  
**Applicability Rules:**  
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **d (Tasting sample):** Required when `gift_wrap` is true.  
- **b (Cookies):** Required when `gift_wrap` and `member` are both true.  
- **a (Tea):** Required when `gift_wrap` and `member` are both true.  
- **f (Extra cushioning pad):** Untested; no evidence confirms or rules out its inclusion.  
- **x (Brand sticker):** Untested; no evidence confirms or rules out its inclusion.  
- **y (Coaster):** Untested; no evidence confirms or rules out its inclusion.  

**Packing & Sealing Procedure:**  
1. Pack `d` (Tasting sample) if `gift_wrap` is true.  
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
4. Pack `b` (Cookies) if `gift_wrap` and `member` are both true.  
5. Pack `a` (Tea) if `gift_wrap` and `member` are both true.  
6. Seal the box only after confirming all required items are included (no extras, no omissions).  

**Unresolved Uncertainty:**  
- **f, x, y:** No historical episodes confirm or deny their inclusion. They may depend on untested attributes (e.g., `first_order`, `courier`) or other combinations not observed in this case.  
- **b/a:** Their inclusion depends on `gift_wrap` and `member`, but this rule could be overridden by other attributes in different contexts.  

**Cited Evidence:**  
- **R06:** The successful box includes `c`, `d`, `e`, `b`, and `a` under `birthday=true`, `gift_wrap=true`, `member=true`, and `first_order=false`. This supports the rules for `c`, `d`, `e`, `b`, and `a`.  
- **No conflicting examples:** No failed attempts or alternative profiles are provided to challenge these rules.  

**Note:** This skill is provisional and applies only to the observed conditions. Additional data is required to validate or refine rules for `f`, `x`, and `y`.
