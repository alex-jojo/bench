---
name: multi-select-gb09-r03
description: |
  Skill: Gift Box Packing Policy (Provisional)
---

### Skill: Gift Box Packing Policy (Provisional)

#### Item Inclusion Rules (Based on R03, a single example):
1. **`c` (Birthday card)**  
   - **Applicability**: Required when `birthday` is **true**.  
   - **Evidence**: Included in R03 where `birthday: true`.  
   - **Uncertainty**: No counterexamples; cannot confirm if it is *only* required for birthdays.

2. **`f` (Extra cushioning pad)**  
   - **Applicability**: [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]  
   - **Evidence**: Included in R03 where `courier: true`.  
   - **Uncertainty**: No data on whether it is required for non-courier deliveries.

3. **`a` (Tea)** and **`b` (Cookies)**  
   - **Applicability**: Possibly included as default items when `gift_wrap: true` and `first_order: false`.  
   - **Evidence**: Both present in R03 (`gift_wrap: true`, `first_order: false`).  
   - **Uncertainty**: No other examples to confirm if they are conditionally required or part of a fixed set.

4. **Other items (`d`, `e`, `x`, `y`)**  
   - **Applicability**: Not required in this case.  
   - **Evidence**: Excluded from R03 despite `gift_wrap: true` (e.g., `e` [ribbon] is not included).  
   - **Uncertainty**: Cannot rule out conditional requirements (e.g., `e` for gift wrap) without further data.

---

#### Packing Procedure:
- Pack **`c`** if `birthday: true`.  
- [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]  
- Pack **`a`** and **`b`** if `gift_wrap: true` and `first_order: false`.  
- Do **not** pack items not explicitly required by the above rules.  
- Seal the box only when all required items are included and no extras are present.

---

#### Unresolved Uncertainties:
- **`a` and `b`**: Are they required for all `gift_wrap: true` orders, or only in specific cases (e.g., non-first orders)?  
- **`e` (ribbon)**: Could it be required for `gift_wrap: true` but excluded here due to other factors (e.g., `member: false`)?  
- **`d`, `x`, `y`**: Are they ever required under any conditions?  

> **Note**: This skill is provisional. Additional trajectories are needed to confirm or refute these rules.
