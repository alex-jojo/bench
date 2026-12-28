---
name: multi-select-gb01-r03
description: |
  Skill: Pack and Seal for Member Orders with No Birthday or Gift Wrap
---

```markdown
### Skill: Pack and Seal for Member Orders with No Birthday or Gift Wrap

**Applicability:**
- **a (Tea):** Required when `member` is true (customer is a store member).  
- **b (Cookies):** Required when `member` is true and `first_order` is false.  
- **c (Birthday card):** Never required when `birthday` is false.  
- **d (Tasting sample):** Never required (no attribute links).  
- **e (Decorative ribbon):** Untested possibility (packed in some cases but not rewarded).  
- **f (Extra cushioning pad):** Untested possibility (packed in some cases but not rewarded).  
- **x (Brand sticker):** Untested possibility (packed in some cases but not rewarded).  
- **y (Coaster):** Untested possibility (packed in some cases but not rewarded).  

**Packing and Sealing Procedure:**  
1. **Pack `a`** if `member` is true.  
2. **Pack `b`** if `member` is true and `first_order` is false.  
3. **Seal** only after confirming the box contains exactly one unit of `a` and `b` (no other items).  

**Unresolved Uncertainty:**  
- Items `e`, `f`, `x`, and `y` may be required in other profiles with different attribute combinations (e.g., `gift_wrap` true or `courier` true).  
- The inclusion of `e` in some cases (e.g., `gift_wrap` true) is unverified and requires further evidence.  
```
