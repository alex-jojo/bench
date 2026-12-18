---
name: multi-select-gb03-r11
description: |
  Gift Box Packing Policy with conditional item inclusion and reuse of e/f logic
---

### Skill: Gift Box Packing Policy with Conditional Item Inclusion  
**Applicability Rules:**  
- **Item c (Birthday card):** Required if `birthday` is true.  
- **Item d (Tasting sample):** Required if `gift_wrap` is true.  
- **Item a (Tea) and b (Cookies):** Unresolved; inclusion correlates with `gift_wrap` and `first_order` being true.  
- **Items e (Decorative ribbon), x (Brand sticker), y (Coaster):** Handled via shared logic.  

**Procedure:**  
1. Pack `d` if `gift_wrap` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: e and f based on conditions]  
3. Pack `c` if `birthday` is true.  
4. Pack `a` and `b` only if `first_order` is true (untested hypothesis).  
5. Seal when the box contains exactly the required items (no extras).  

**Unresolved Uncertainty:**  
- The inclusion of `a` and `b` may depend on `first_order` or other attributes.  
- `x` and `y` could be required under different conditions (e.g., `member` or `gift_wrap`), but no evidence is provided.  

**Cited Evidence:**  
- Trajectory `R11` (step 1–5): Items `d`, `f`, `a`, `c`, and `b` were packed for `birthday=true`, `gift_wrap=true`, `courier=true`, and `first_order=true`.  

**Verification:**  
- Confirm e is present when gift_wrap is true  
- Confirm f is present when courier is true  
- Ensure no other items are included  

**Constraints / Guardrails:**  
- Only handles e/f inclusion via shared logic  
- Does not override other item rules  
- Requires explicit attribute checks
