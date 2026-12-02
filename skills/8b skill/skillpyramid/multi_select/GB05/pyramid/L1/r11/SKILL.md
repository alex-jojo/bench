---
name: multi-select-gb05-r11
description: |
  Gift Box Packing Rules Based on Order Attributes (reused core logic)
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  - **Evidence:** Trajectory `R11` (step 1) includes `c` when `birthday` is true.  

- **Item `a` (Tea):** Required **if** `gift_wrap` is true.  
  - **Evidence:** Trajectory `R11` (steps 2–4) includes `a` when `gift_wrap` is true.  

- **Item `b` (Cookies):** Required **if** `gift_wrap` is true.  
  - **Evidence:** Trajectory `R11` (step 4) includes `b` when `gift_wrap` is true.  

- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  - **Evidence:** Trajectory `R11` (step 3) includes `e` when `gift_wrap` is true.  

- **Items `d`, `f`, `x`, `y`:** Not required in this profile.  
  - **Evidence:** Trajectory `R11` excludes these items despite `gift_wrap` being true.  

#### Packing and Sealing Procedure
1. [reuse skill: attribute-to-item-mapping | when: attribute-based item inclusion | provides: conditional item selection]  
2. **Seal** the box once all required items are included and no unneeded items are present.  

#### Unresolved Uncertainty
- **Item `a`, `b`, and `e`:** Could depend on combinations of attributes (e.g., `gift_wrap` + `birthday`), but no data confirms this.  
- **Items `d`, `f`, `x`, `y`:** No evidence rules out their inclusion under other attribute combinations (e.g., `member` = true or `courier` = true).  

#### Cited Evidence
- Trajectory `R11` (steps 1–4) confirms inclusion of `c`, `a`, `b`, and `e` under `birthday` = true and `gift_wrap` = true.  
- No conflicting examples exist to invalidate these rules.
