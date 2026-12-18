---
name: multi-select-gb02-r01
description: |
  Gift Box Packing for Birthday Orders with Gift Wrap (reused from conditional-item-inclusion)
---

### Skill: Gift Box Packing for Birthday Orders with Gift Wrap (reused from conditional-item-inclusion)

**Applicability Rules:**  
- **a (Tea):** Required when `gift_wrap` is true or `first_order` is true.  
- **b (Cookies):** Required when `gift_wrap` is true or `first_order` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Unresolved; may depend on untested conditions (e.g., `courier` or `member`).  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: conditional item inclusion]  
2. Seal only when the box contains exactly the required items (no extras).  

**Unresolved Uncertainty:**  
- The role of `first_order` in requiring `a`/`b` remains untested.  
- Whether `y` (Coaster) is required under unobserved conditions (e.g., `courier` = true) is unresolved.  

**Evidence:**  
- In **R01** (birthday: true, gift_wrap: true, first_order: true), the failed box lacked `c` (Birthday card) and included `x` (Brand sticker). This confirms `c` is required for `birthday` = true and `x` is never required.  
- The reward for packing `x` was 0, reinforcing it as an unneeded item.  
- The inclusion of `a` and `b` in the failed attempt suggests they may be required for `gift_wrap` = true or `first_order` = true, but this is not definitively proven.

**Verification:**  
- Confirm that the box contains exactly the items specified by the active attributes.  
- Ensure no unneeded items are included (e.g., `x`, `y`, `f` unless explicitly required).  

**Constraints / Guardrails:**  
- Only includes items with confirmed conditions (e.g., `e` for `gift_wrap`, `c` for `birthday`).  
- Excludes items with unresolved or varying conditions (e.g., `f`, `x`, `y`).  
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`).  

**Output:**  
- A sealed box containing exactly the items required by the active order attributes.
