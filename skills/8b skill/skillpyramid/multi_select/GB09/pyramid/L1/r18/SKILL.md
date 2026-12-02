---
name: multi-select-gb09-r18
description: |
  Skill: Gift Box Packing Rules with reuse of courier-specific logic
---

### Skill: Gift Box Packing Rules  
**Applicability:**  
- **Item 'f' (Extra cushioning pad):** Required **if** `courier` is true.  
- **Item 'a' (Tea) and 'b' (Cookies):** Required **if** `first_order` is true.  
- **Item 'c' (Birthday card):** Possibly required **if** `birthday` is true **and** `gift_wrap` is true (untested; evidence rules out inclusion when `gift_wrap` is false).  
- **Item 'e' (Decorative ribbon):** Possibly required **if** `gift_wrap` is true (untested).  
- **Item 'x' (Brand sticker) and 'y' (Coaster):** No clear rule established; may depend on unobserved attributes.  

**Procedure:**  
1. Pack `a` (Tea) if `first_order` is true.  
2. Pack `b` (Cookies) if `first_order` is true.  
[reuse skill: pack-f-if-courier | when: courier is true | provides: pack 'f']  
4. Seal the box only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The absence of `c` (Birthday card) in the successful box (despite `birthday` being true) suggests `gift_wrap` may be a prerequisite for its inclusion, but this is untested.  
- The roles of `e`, `x`, and `y` remain undetermined due to lack of contrasting examples.  

**Citation:**  
- Trajectory R18: `courier` = true, `first_order` = true, `gift_wrap` = false. The successful box includes `a`, `b`, and `f`, confirming their inclusion under these conditions.
