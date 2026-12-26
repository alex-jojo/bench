---
name: multi-select-gb08-r06
description: |
  Skill: Gift Box Packing Rules for Profile-11
---

### Skill: Gift Box Packing Rules for Profile-11  
**Applicability Conditions:**  
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
- **Item `d` (Tasting sample):** Required **if** `gift_wrap` is true.  
- **Item `b` (Cookies) and `a` (Tea):** Required **if** `gift_wrap` is true.  
- **Items `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster):** Not required in this profile.  

**Packing Procedure:**  
1. Pack `d` (Tasting sample) if `gift_wrap` is true.  
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Pack `b` (Cookies) and `a` (Tea) if `gift_wrap` is true.  
4. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
5. Seal the box after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The inclusion of `b`, `a`, and `d` under `gift_wrap` may depend on additional unstated rules (e.g., standard gift bundles).  
- The absence of `f`, `x`, and `y` in this profile does not rule out their necessity in other profiles (e.g., `courier` or `first_order` scenarios).  

**Evidence Basis:**  
- Trajectory `R06` (successful seal) includes `c`, `d`, `b`, `a`, and `e` when `birthday` and `gift_wrap` are true.  
- No conflicting examples are provided to rule out alternative conditions (e.g., `member` or `first_order` influencing item selection).
