---
name: multi-select-gb01-r18
description: |
  Skill: Gift Packing for Birthday with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Required if `first_order` is true (this profile has `first_order` = true).  
- **b (Cookies):** Required if `gift_wrap` is true (this profile has `gift_wrap` = true).  
- **c (Birthday card):** Required if `birthday` is true (this profile has `birthday` = true).  
- **e (Decorative ribbon):** Required if `gift_wrap` is true (this profile has `gift_wrap` = true).  
- **Other items (d, f, x, y):** Not required based on attributes.  

**Packing and Sealing Procedure:**
1. **Pack** `c` (Birthday card) for the `birthday` attribute.  
2. **Pack** `b` (Cookies) for the `gift_wrap` attribute.  
3. **Pack** `a` (Tea) for the `first_order` attribute.  
4. **Pack** `e` (Decorative ribbon) for the `gift_wrap` attribute.  
5. Call `seal()` only after confirming the box contains exactly the required items (c, b, a, e).  

**Unresolved Uncertainty:**  
- The inclusion of `a` (Tea) is supported by `first_order` = true, but the sealed box in R18 (with a, b, c) was incorrect, suggesting `e` (ribbon) is also required. However, the recorded attempt did not include `e`, leading to task_success = false. This implies `e` is required for `gift_wrap`, but the policy may allow alternative interpretations.  
- The presence of `b` (Cookies) and `a` (Tea) in the box may be untested possibilities, as the correct box should include `e` for `gift_wrap`.  
```
