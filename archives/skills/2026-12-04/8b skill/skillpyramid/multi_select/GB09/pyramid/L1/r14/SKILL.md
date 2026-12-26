---
name: multi-select-gb09-r14
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Courier Handling
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Courier Handling

#### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: In R14, `birthday: true` and item `c` was included in the sealed box.  
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In R14, `gift_wrap: true` and item `e` was included in the sealed box.  
- **a (Tea), b (Cookies), d (Tasting sample)**: May be required **if** `first_order` is true.  
  *Unresolved*: This pattern is observed in R14 (`first_order: true` and these items were included), but no other examples confirm or refute this rule.  
- [reuse skill: pack-f-if-courier | when: `courier` is true | provides: Courier-specific cushioning pad]  

#### Packing and Sealing Procedure
1. **Pack** items based on the following order:  
   - Always include `c` if `birthday: true`.  
   - Always include `e` if `gift_wrap: true`.  
   - Include `a`, `b`, and `d` if `first_order: true` (unconfirmed but observed in R14).  
2. **Seal** the box **only** when it contains exactly the required items (no extra or missing units).  

#### Unresolved Uncertainty
- The inclusion of `a`, `b`, and `d` under `first_order: true` is **not definitively proven**.  
- The conditions for `x` (Brand sticker) and `y` (Coaster) are **untested** and could depend on attributes not observed in this case (e.g., `member`, `courier`).  
- No evidence rules out the possibility that `member` might influence item inclusion.  

#### Cited Evidence
- **R14**: `birthday: true`, `gift_wrap: true`, `first_order: true` → items `c`, `e`, `a`, `b`, `d` included.  
- No conflicting data in this trajectory.
