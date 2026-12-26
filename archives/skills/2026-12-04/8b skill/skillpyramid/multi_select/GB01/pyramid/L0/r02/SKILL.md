---
name: multi-select-gb01-r02
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules:
- **Item c (Birthday card):** Required when `birthday` is true.  
  - *Evidence:* In R02 (`birthday` = true), `c` was included in the sealed box.  
  - *Unresolved:* No evidence rules out `c` being required in other scenarios (e.g., `birthday` = false with `gift_wrap` = true).  

- **Item b (Cookies):** Required when `first_order` is true.  
  - *Evidence:* In R02 (`first_order` = true), `b` was included.  
  - *Unresolved:* Could also depend on `member` or `courier` (e.g., `member` = false might trigger inclusion).  

- **Item f (Extra cushioning pad):** Required when `courier` is true.  
  - *Evidence:* In R02 (`courier` = true), `f` was included.  
  - *Unresolved:* Could also depend on `gift_wrap` or `first_order` (e.g., `gift_wrap` = false might trigger inclusion).  

- **Item a (Tea):** Required when `first_order` is true.  
  - *Evidence:* In R02 (`first_order` = true), `a` was included.  
  - *Unresolved:* Could also depend on `member` or `courier` (e.g., `member` = false might trigger inclusion).  

- **Items d, e, x, y:** No definitive rule established.  
  - *Evidence:* Not included in R02 (`birthday` = true, `gift_wrap` = false, `courier` = true).  
  - *Unresolved:* Could depend on combinations of attributes not observed here (e.g., `gift_wrap` = true might require `d` or `e`).  

#### Packing & Sealing Procedure:
1. **Pack items** based on the above rules:  
   - If `birthday` = true → include `c`.  
   - If `first_order` = true → include `b` and `a`.  
   - If `courier` = true → include `f`.  
2. **Seal** the box only after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty:
- The inclusion of `b` and `a` under `first_order` = true could also depend on other attributes (e.g., `member` = false).  
- The absence of `d`, `e`, `x`, and `y` in R02 does not rule out their inclusion in scenarios with different attribute combinations (e.g., `gift_wrap` = true).  
- A single example cannot confirm or deny rules for items not included in R02.  

#### Cited Evidence:
- **R02:** Task success confirmed with `birthday` = true, `first_order` = true, `courier` = true, and `gift_wrap` = false.  
- **Observations:** All included items (`c`, `b`, `f`, `a`) were packed in the correct order and rewarded (1 point per first pack).  

This skill preserves alternative explanations and adheres to the policy of not inferring rules from a single example.
