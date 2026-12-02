---
name: multi-select-gb03-r18
description: |
  Gift Packing Skill (Profile-22)
---

```markdown
## Gift Packing Skill (Profile-22)

### Applicability Rules
- **a (Tea):** Required if `first_order` is true. Observed in R18 (step 3) for a first_order with gift_wrap=false.  
- **b (Cookies):** Required if `first_order` is true. Observed in R18 (step 1) for a first_order with gift_wrap=false.  
- **d (Tasting sample):** Required if `first_order` is true. Observed in R18 (step 2) for a first_order with gift_wrap=false.  
- **e (Decorative ribbon):** Never required when `gift_wrap` is false. Ruled out in R18 (gift_wrap=false, e absent).  
- **x (Brand sticker):** Unresolved. No evidence in R18. May depend on `member` or `courier`.  
- **y (Coaster):** Unresolved. No evidence in R18. May depend on `member` or `courier`.  

### Packing & Sealing Procedure
1. Pack `b` (Cookies) first if `first_order` is true.  
2. Pack `d` (Tasting sample) next if `first_order` is true.  
3. Pack `a` (Tea) if `first_order` is true.  
4. Seal only after confirming all required items are included (no extra or missing units).  

### Unresolved Uncertainties
- **x (Brand sticker):** Could be required for `member=true` (observed in R18) but not included.  
- **y (Coaster):** Could be required for `courier=true` (observed in R18) but not included.  
- **e (Decorative ribbon):** Might be required for `gift_wrap=true` (not tested in R18).  

### Evidence Cited
- R18: `first_order=true`, `gift_wrap=false`, and the sealed box contains `a`, `b`, `d` (steps 1–3).  
- R18: `gift_wrap=false` correlates with absence of `e` (step 4).  
```
