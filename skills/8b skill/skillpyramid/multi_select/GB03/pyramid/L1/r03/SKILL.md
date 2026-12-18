---
name: multi-select-gb03-r03
description: |
  Skill: Gift Box Packing Rules for Profile-09 with reusable e/f inclusion
---

### Skill: Gift Box Packing Rules for Profile-09  

#### Applicability Rules  
- **Item `c` (Birthday card):** Always required when `birthday` is true.  
  - *Evidence:* In R03, `birthday` was true, and the box included `c`.  
  - *Unresolved:* No conflicting examples to rule out alternative conditions.  

- **Item `a` (Tea) and `b` (Cookies):** Possibly required when `gift_wrap` is true, but this is untested.  
  - *Evidence:* In R03, `gift_wrap` was true, and both were included.  
  - *Unresolved:* No examples to confirm or refute this pattern.  

- **Items `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster):** Not included in this case.  
  - *Evidence:* Not packed in R03.  
  - *Unresolved:* Conditions for their inclusion remain undetermined.  

#### Packing and Sealing Procedure  
1. [reuse skill: conditional-include-e-f | when: gift_wrap or courier | provides: e/f inclusion]  
2. **Pack `c`** if `birthday` is true.  
3. **Pack `a` and `b`** when `gift_wrap` is true (untested hypothesis).  
4. **Seal** only after confirming the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty  
- The inclusion of `a` and `b` under `gift_wrap` is untested.  
- No examples exist to confirm or refute conditions for `d`, `x`, and `y`.  
- The policy may involve additional attributes (e.g., `member`, `first_order`, `courier`) not observed in this single trajectory.  

#### Cited Observations  
- **R03:** `birthday` = true, `gift_wrap` = true, and the box included `c`, `e`, `a`, and `b` (trajectory ID: R03, steps 1–5).  
- **No conflicting examples** to rule out alternative conditions.
