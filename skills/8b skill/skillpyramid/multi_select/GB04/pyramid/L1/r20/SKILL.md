---
name: multi-select-gb04-r20
description: |
  Skill: Gift Box Packing Policy for Profile-25 with base gift wrap reuse
---

### Skill: Gift Box Packing Policy for Profile-25

#### Applicability Rules
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  - **Evidence:** In trajectory R20, `birthday` is true, and `c` is included in the sealed box.  

- **Item `f` (Extra cushioning pad):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In trajectory R20, `gift_wrap` is true, and `f` is included.  

- **Items `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster):** Never required under the observed conditions.  
  - **Evidence:** In trajectory R20, these items are absent from the sealed box despite `gift_wrap` being true.  

#### Packing and Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items a, b, e]  
2. **Pack `c`** if `birthday` is true.  
3. **Pack `f`** if `gift_wrap` is true.  
4. **Avoid** `d`, `x`, `y` unless further evidence confirms their inclusion.  
5. **Seal** only when the box contains exactly the required items (no extras).  

#### Verification
- Confirm the box contains:  
  - Base items `a`, `b`, `e` from `gift-wrap-base-items`  
  - Conditional items `c` (if `birthday` is true) and `f` (if `gift_wrap` is true)  
- Ensure no unneeded items are included.  

#### Constraints / Guardrails
- Relies on `gift-wrap-base-items` for core gift wrap requirements.  
- Additional items (`c`, `f`) are added based on explicit conditions.  
- No item removal is allowed.  
- Excluded items (`d`, `x`, `y`) remain unconfirmed under current conditions.  

#### Cited Evidence
- **Trajectory R20:** `birthday` = true, `gift_wrap` = true, sealed box contains `a`, `b`, `c`, `f`.  
- **Excluded Items:** `d`, `x`, `y` are absent, ruling out their inclusion under these conditions.
