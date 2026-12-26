---
name: multi-select-gb02-r11
description: |
  Skill: Gift Box Packing Rules with Tea and Cookies Base Requirement
---

### Skill: Gift Box Packing Rules with Tea and Cookies Base Requirement  
**Applicability:**  
- **c (Birthday card):** Required when `birthday` is **true**.  
- **e (Decorative ribbon):** Required when `gift_wrap` is **true**.  
- **d (Tasting sample):** Required when `first_order` is **true**.  
- **f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not included in this case; **no evidence** for inclusion conditions (could be optional or excluded by default).  

**Procedure:**  
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: a (Tea), b (Cookies)]  
2. Pack **c** if `birthday` is true.  
3. Pack **e** if `gift_wrap` is true.  
4. Pack **d** if `first_order` is true.  
5. Seal when the box contains exactly the required items (no extras).  

**Verification:**  
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill  
- Confirm conditional items (c, e, d) are present based on attributes  
- No other items should be present from this skill's execution  

**Constraints / Guardrails:**  
- This skill must be used before any conditional packing operations  
- Cannot be combined with skills that conditionally add "a" or "b"  
- Must be executed within the 12-call limit
