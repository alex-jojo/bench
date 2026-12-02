---
name: multi-select-gb04-r05
description: |
  Gift Box Packing Rules for Profile-27 with conditional item inclusion delegation
---

# Gift Box Packing Rules for Profile-27  
**Applicability:**  
- **c (Birthday card):** Required if `birthday` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **b (Cookies):** Required if `gift_wrap` is true.  
- **a (Tea):** Required if `member` is true.  
- **d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster):** No evidence of inclusion or exclusion in this profile.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: `birthday`, `courier`, `gift_wrap`, `member` are known | provides: conditional item inclusion for c, f, b, a]  
2. Seal the box only after including all required items (no extras).  

**Unresolved Uncertainty:**  
- The inclusion of `a` (Tea) is tied to `member` being true, but this rule could apply to other profiles with `member` = true.  
- `b` (Cookies) and `a` (Tea) may depend on combinations of attributes (e.g., `gift_wrap` + `member`), but this requires further validation.  
- Items `d`, `e`, `x`, and `y` have no observed inclusion/exclusion in this profile.  

**Cited Evidence:**  
- Trajectory `R05`: `birthday` = true → `c` included; `courier` = true → `f` included; `gift_wrap` = true → `b` included; `member` = true → `a` included.  
- No conflicting evidence in this single example.  

**Notes:**  
- This skill is provisional and applies only to the observed conditions in `R05`.  
- Other profiles may require different rules for items `a`, `b`, and others.
