---
name: multi-select-gb06-r07
description: |
  When to use multi-select-gb06-r07.
---

### Skill: Gift Packing for Birthday with Gift Wrap and Courier Delivery

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **b (Cookies):** Untested; included in this case but not determined by attributes.  
- **a (Tea):** Untested; included in this case but not determined by attributes.  
- **d (Tasting sample):** Never required.  
- **x (Brand sticker):** Never required (despite `member` being true).  
- **y (Coaster):** Never required.  

**Packing Procedure:**  
1. [reuse skill: attribute-driven-packing | when: birthday is true, gift_wrap is true, courier is true | provides: packing items based on order attributes]  
2. Ensure exactly one unit of each required item and no extras.  

**Sealing Procedure:**  
- Seal only after packing exactly the required items (c, e, f) and any untested items (b, a) if included.  

**Unresolved Uncertainty:**  
- **b (Cookies)** and **a (Tea)** may be required under additional untested conditions (e.g., `member` or `first_order`).  
- **x (Brand sticker)** is not required even when `member` is true, contradicting potential expectations.  
- **d (Tasting sample)** is explicitly excluded, but no evidence rules it out entirely.
