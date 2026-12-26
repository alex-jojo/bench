---
name: multi-select-gb07-r15
description: |
  Skill: Gift Packing for Birthday with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **x (Brand sticker):** Required when `gift_wrap` is true.  
- **a (Tea), b (Cookies), f (Extra cushioning pad), y (Coaster):** Not required in this profile.  

**Packing and Sealing Procedure:**  
1. **Pack** `c`, `e`, and `x` based on `birthday` and `gift_wrap` attributes.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item (c, e, x) and no others.  

**Unresolved Uncertainty:**  
- **a (Tea) and b (Cookies):** Their inclusion in the box (R15) suggests they may be required in other profiles, but no evidence confirms this in the current context.  
- **f (Extra cushioning pad):** Not included in the sealed box, but its requirement depends on untested attributes (e.g., `member` or `first_order`).  

**Evidence:**  
- **R15:** The sealed box contained `b`, `x`, `c`, `e`, and `a`, but `task_success` was false, indicating the box included unneeded items (e.g., `a`, `b`).  
- **Policy:** Items are required based on up to two attributes; `c` (birthday), `e` (gift_wrap), and `x` (gift_wrap) are confirmed.  
```
