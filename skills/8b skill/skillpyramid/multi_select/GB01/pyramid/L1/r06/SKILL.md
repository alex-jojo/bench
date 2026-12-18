---
name: multi-select-gb01-r06
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules:
- **Item c (Birthday card):** Required if `birthday` is true.  
- **Item d (Tasting sample):** Required if `first_order` is true.  
- **Item a (Tea) and b (Cookies):** Always required.  
- **Item e (Decorative ribbon):** Included when `gift_wrap` is true (managed by reusable logic).  
- **Items f (Extra cushioning pad), x (Brand sticker), y (Coaster):** No clear rule.  

#### Packing & Sealing Procedure:
1. [reuse skill: conditional-item-inclusion | when: birthday, gift_wrap, courier | provides: includes c, e, f]
2. Pack `d` if `first_order` is true.  
3. Always pack `a` and `b`.  
4. Seal only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty:
- **Items a and b:** Could depend on `member` or `courier` attributes, but no evidence exists.  
- **Items f, x, y:** No observed patterns. May require additional trajectories for validation.  

#### Notes:
- Trajectory R06 failed (`task_success`: false), indicating the box may have included unnecessary items (e.g., `a`/`b` if not required) or omitted required ones.  
- The policy may prioritize `birthday` and `first_order` over other attributes, but this is untested.
