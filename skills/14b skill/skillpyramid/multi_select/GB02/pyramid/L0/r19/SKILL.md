---
name: multi-select-gb02-r19
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### Applicability Rules
- **e (Decorative ribbon):** Always required when `gift_wrap` is true.  
  - Observed in R19 with `gift_wrap: true` and included in the box.  
  - Reward for `e` was 1 (first successful pack), suggesting it was a required item.  

- **a (Tea):** Required in this profile (`birthday: true`, `first_order: false`).  
  - Packed in R19 and rewarded (1 point).  
  - No evidence yet for conditional exclusion.  

- **b (Cookies):** Required in this profile (`birthday: true`, `first_order: false`).  
  - Packed in R19 and rewarded (1 point).  
  - No evidence yet for conditional exclusion.  

- **f (Extra cushioning pad):** Possibly unneeded in this profile.  
  - Packed in R19 but rewarded 0, indicating it was not required.  
  - May be excluded unless other attributes (e.g., `courier: true`) apply.  

- **c (Birthday card):** Likely required when `birthday: true`.  
  - Not packed in R19, which failed (`task_success: false`).  
  - Absence may have caused failure, but this is unconfirmed (single example).  

- **x (Brand sticker), y (Coaster), d (Tasting sample):** No evidence of inclusion in this profile.  
  - Not packed in R19.  

#### Procedure
1. Check `gift_wrap`. If true, pack **e (Decorative ribbon)**.  
2. If `birthday: true`, pack **c (Birthday card)** (provisional).  
3. Pack **a (Tea)** and **b (Cookies)** regardless of other attributes (provisional).  
4. Avoid **f (Extra cushioning pad)** unless other conditions (not observed here).  
5. Seal the box only when all required items are present.  

#### Uncertainties
- **c (Birthday card):** Not packed in R19 despite `birthday: true`. Could be required or optional; need more data.  
- **a (Tea)** and **b (Cookies):** No explicit rule yet; their inclusion may depend on untested attributes (e.g., `first_order`).  
- **f (Extra cushioning pad):** May be conditionally required (e.g., `courier: true`), but not in this case.  

#### Cited Evidence
- R19: `gift_wrap: true` → `e` included (rewarded 1).  
- R19: `birthday: true` but `c` absent → potential missing requirement.  
- R19: `f` packed but rewarded 0 → likely unneeded.
