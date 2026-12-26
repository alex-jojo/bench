---
name: multi-select-gb02-r03
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules
- **`a` (Tea):** Required when `birthday` is true and `gift_wrap` is true.  
- **`b` (Cookies):** Required when `birthday` is true and `gift_wrap` is true.  
- **`c` (Birthday card):** Always required when `birthday` is true.  
- **`d` (Tasting sample):** Not required. Packing it in this case led to task failure.  
- **`e` (Decorative ribbon):** Required when `gift_wrap` is true.  
- **`f` (Extra cushioning pad):** Not tested in this profile.  
- **`x` (Brand sticker):** Not tested in this profile.  
- **`y` (Coaster):** Not tested in this profile.  

#### Procedure
1. Pack **`c`** (Birthday card) if `birthday` is true.  
2. Pack **`e`** (Decorative ribbon) if `gift_wrap` is true.  
3. Pack **`a`** (Tea) and **`b`** (Cookies) if both `birthday` and `gift_wrap` are true.  
4. **Do not** pack **`d`** (Tasting sample) in this profile.  
5. Seal the box only when it contains exactly one unit of `a`, `b`, `c`, and `e`.  

#### Uncertainty
- **Unresolved:** The inclusion of `a` and `b` (Tea and Cookies) is inferred from rewards but not explicitly tied to order attributes. Other profiles may vary.  
- **Untested:** Items `f`, `x`, and `y` are not addressed in this trajectory.  

#### Cited Evidence
- **Trajectory R03:** Task failed due to inclusion of unneeded `d` (reward 0). Required items `a`, `b`, `c`, and `e` earned rewards (1).  

> Note: A single example cannot confirm always/never rules. Alternative explanations (e.g., `a` and `b` being optional) remain unresolved.
