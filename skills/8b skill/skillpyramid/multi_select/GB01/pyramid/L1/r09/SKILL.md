---
name: multi-select-gb01-r09
description: |
  Skill for gift box packing with conditional item inclusion and supplemental rules
---

### Skill: Gift Box Packing with Conditional Item Inclusion

#### Applicability Entries
- **Items 'c' (Birthday card), 'e' (Decorative ribbon), and 'f' (Extra cushioning pad):** Governed by the `conditional-item-inclusion` skill based on `birthday`, `gift_wrap`, and `courier` attributes.  
- **Item 'a' (Tea) and 'b' (Cookies):** Included when `gift_wrap` is true (untested possibility).  
- **Items 'd' (Tasting sample), 'x' (Brand sticker), 'y' (Coaster):** Subject to separate rules not defined here.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` are true | provides: conditional inclusion of items c, e, and f]  
2. **Pack 'a' (Tea) and 'b' (Cookies)** if `gift_wrap` is true.  
3. **Avoid** adding 'd', 'x', 'y' unless explicitly required by other attributes (e.g., `first_order`).  
4. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **'a' and 'b'** may depend on attributes beyond `gift_wrap` (e.g., `first_order`), but this is untested.  
- **'d', 'x', 'y'** may have dependencies on other attributes (e.g., `courier` for 'f'), but no evidence exists to confirm.  

#### Cited Trajectory
- **R09:** Confirmed inclusion of 'e' with `gift_wrap` = true. Excluded 'c' when `birthday` = false.
