---
name: multi-select-gb08-r05
description: |
  Skill: Gift Box Packing Rules
---

### Skill: Gift Box Packing Rules

**Applicability Rules:**
- **c (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In R05, `birthday` was true, but the final box lacked `c`, leading to task failure. This implies `c` is required when `birthday` is true.  
- **e (Decorative ribbon) and y (Coaster):** May be required **if** `gift_wrap` is true.  
  *Evidence:* In R05, `gift_wrap` was false, yet `e` and `y` were packed (reward 0), suggesting they are unneeded here. However, their inclusion in other profiles (not shown) could depend on `gift_wrap`.  
- **a (Tea) and b (Cookies):** Always required.  
  *Evidence:* Both were packed and rewarded (1 point), indicating they are consistently included regardless of attributes.  
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker):** No clear rule.  
  *Unresolved:* Their inclusion in R05 (reward 0 for `d` and `f`) suggests they are optional. Further data is needed to determine conditions.  

**Procedure:**  
1. Pack `a` and `b` always.  
2. Pack `c` **only if** `birthday` is true.  
3. Pack `e` and `y` **only if** `gift_wrap` is true.  
4. Avoid `d`, `f`, and `x` unless additional attributes (e.g., `courier`, `member`) apply.  
5. Seal when the box contains exactly the required items.  

**Unresolved Uncertainty:**  
- The conditions for `d`, `f`, and `x` remain undetermined.  
- The role of `first_order` or `member` in requiring items is not established.  
- The inclusion of `e` and `y` in R05 (despite `gift_wrap` being false) may reflect an error or an untested policy.  

**Citations:**  
- R05: Task failure due to missing `c` when `birthday` was true.  
- R05: `e` and `y` packed but rewarded 0, indicating they are not required in this profile.
