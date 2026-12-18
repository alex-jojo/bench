---
name: multi-select-gb10-r07
description: |
  Gift packing with core gift-wrap subskill and conditional additions
---

### Gift Packing with Core Gift-Wrap Subskill and Conditional Additions

#### Applicability Rules
- **Item a (Tea):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In R07 (`gift_wrap: true`), `a` was packed (rewarded) and included in the final box.  
- **Item b (Cookies):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In R07 (`gift_wrap: true`), `b` was packed (rewarded) and included in the final box.  
- **Item f (Extra cushioning pad):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In R07 (`gift_wrap: true`), `f` was packed (rewarded) and included in the final box.  
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  - **Evidence:** In R07 (`birthday: true`), `c` was packed (rewarded) and included in the final box.  
- **Item x (Brand sticker):** **Not required** when `gift_wrap` is true.  
  - **Evidence:** In R07, `x` was packed (rewarded 0), indicating it was unnecessary for the profile.  

#### Packing & Sealing Procedure
1. **[reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: packs a, b, f for gift wrap]**  
   - This handles the shared operation of packing Tea (a), Cookies (b), and Extra cushioning pad (f) when `gift_wrap` is true.  

2. **Pack `c`** if `birthday` is true.  
3. **Avoid packing `x`** when `gift_wrap` is true (as seen in R07).  
4. Pack additional items (e.g., `d`, `e`, `y`) only if explicitly required by the order or shelf context.  
5. **Seal** only when the box contains exactly the required items (no extras or omissions).  

#### Unresolved Uncertainty
- Whether `e` (Decorative ribbon) is required for `gift_wrap` (absent in R07 but not ruled out).  
- Whether `y` (Coaster) is required for `gift_wrap` (absent in R07 but untested).  

#### Cited Trajectory
- **R07:** Failed task with `birthday: true`, `gift_wrap: true`, and final box missing `e`/`y` (but including `c`/`f`).  

**Note:** This skill applies only to the observed profile (`birthday: true`, `gift_wrap: true`). Other profiles may require adjustments.
