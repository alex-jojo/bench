---
name: multi-select-gb01-r07
description: |
  Gift Box Packing Policy delegating conditional item inclusion to a reusable skill
---

### Skill: Gift Box Packing Policy  
**Applicability Rules**  
- **Item c (Birthday card):** Required **if** `birthday` is true.  
- **Item e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
- **Item f (Extra cushioning pad):** Required **if** `gift_wrap` is true.  

**Procedure**  
1. [reuse skill: conditional-item-inclusion | when: `birthday`/`gift_wrap`/`courier` attributes are true | provides: conditional inclusion of c, e, f]  
2. For other items (a, b, x, y), follow untested rules based on additional attributes.  

**Unresolved Uncertainty**  
- The inclusion of a, b, x, and y cannot be generalized due to limited data.  
- Alternative explanations: `first_order` = true might require a and b, while `courier` = true might require y.  

**Citations**  
- R07: `gift_wrap` = true → e and f included; `birthday` = false → c excluded.
