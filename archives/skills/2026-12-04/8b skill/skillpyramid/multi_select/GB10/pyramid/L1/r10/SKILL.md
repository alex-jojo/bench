---
name: multi-select-gb10-r10
description: |
  Skill: Gift Box Packing Rule for Profile-28 with conditional item inclusion
---

### Skill: Gift Box Packing Rule for Profile-28  
**Applicability Rules:**  
- **Item `a` (Tea):** Required if `gift_wrap` is true **and** `first_order` is true.  
- **Item `b` (Cookies):** Required if `gift_wrap` is true **and** `first_order` is true.  
- **Item `f` (Extra cushioning pad):** Required if `gift_wrap` is true.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: gift_wrap and first_order are true | provides: conditional item checks for a and b]  
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: conditional item check for f]  
3. Seal the box only after confirming all required items are included.  

**Verification:**  
Confirm the output list matches exactly the items required by the evaluated attributes, with no extras or omissions.  

**Constraints / Guardrails:**  
- Items are included only if their conditions are explicitly met.  
- No item is added unless its inclusion rule is triggered by at least one attribute.
