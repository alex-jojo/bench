---
name: multi-select-gb04-r11
description: |
  Skill: Gift Box Packing Policy (Provisional) with base gift wrap requirements
---

### Skill: Gift Box Packing Policy (Provisional)  
**Applicability Rules (Based on R11):**  
- **Item `a` (Tea):** Required if `member` is true **and** `first_order` is true.  
- **Item `d` (Tasting sample):** Required if `first_order` is true **and** `gift_wrap` is false.  
- **Item `b` (Cookies):** Required if `member` is true **and** `courier` is true.  
- **Items `c`, `f`, `x`, `y`:** No clear inclusion condition established in this trajectory.  

**Procedure:**  
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items a, b, e]  
2. Pack `a` (Tea) if the customer is a member (`member=true`) and it is their first order (`first_order=true`).  
3. Pack `d` (Tasting sample) if it is the customer’s first order (`first_order=true`) and gift wrapping is not requested (`gift_wrap=false`).  
4. Pack `b` (Cookies) if the customer is a member (`member=true`) and delivery is via courier (`courier=true`).  
5. Seal the box only after confirming all required items are included (no extra or missing units).  

**Unresolved Uncertainty:**  
- The conditions for `c` (Birthday card), `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) remain untested.  
- The observed inclusion of `a`, `d`, and `b` may depend on other attribute combinations (e.g., `member` and `courier` for `b`) not yet validated.  
- No failed attempts in this trajectory provide constraints to rule out alternative rules (e.g., `first_order` alone for `d`).  

**Citation:** Trajectory `R11` (steps 1–4) shows a successful box containing `a`, `d`, and `b` under `member=true`, `first_order=true`, `gift_wrap=false`, and `courier=true`.
