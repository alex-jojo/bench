---
name: multi-select-gb07-r08
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Entries
- **Item c (Birthday card):** Required **only if** `birthday` is `true`.  
  - **Evidence:** In the failed attempt (R08), `birthday` was `false`, but the agent included `c` (birthday card). This suggests the card is **not required** when `birthday` is `false`.  
  - **Unresolved:** No other examples confirm if `c` is required under other conditions (e.g., `member` or `first_order`).  

- **Item y (Coaster):** Required **only if** `gift_wrap` is `true`.  
  - **Evidence:** In R08, `gift_wrap` was `false`, but the agent included `y`. This implies the coaster is **not required** when `gift_wrap` is `false`.  
  - **Unresolved:** No examples confirm if `y` is required under other conditions (e.g., `courier` or `first_order`).  

- **Item a (Tea):** Always required.  
  - **Evidence:** Included in R08, and no evidence rules it out.  
  - **Unresolved:** Could depend on untested attributes (e.g., `member` or `first_order`).  

- **Item b (Cookies):** Always required.  
  - **Evidence:** Included in R08, and no evidence rules it out.  
  - **Unresolved:** Could depend on untested attributes (e.g., `courier`).  

- **Item d (Tasting sample):** Always required.  
  - **Evidence:** Included in R08, and no evidence rules it out.  
  - **Unresolved:** Could depend on untested attributes (e.g., `first_order`).  

- **Item f (Extra cushioning pad):** Always required.  
  - **Evidence:** Included in R08, and no evidence rules it out.  
  - **Unresolved:** Could depend on untested attributes (e.g., `courier`).  

#### Packing and Sealing Procedure
1. **Pack items** `a`, `b`, `d`, and `f` **always** (regardless of attributes).  
2. **Pack item y (coaster)** **only if** `gift_wrap` is `true`.  
3. **Pack item c (birthday card)** **only if** `birthday` is `true`.  
4. **Seal** the box **only** when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items a, b, d, f:** No evidence confirms or denies dependencies on attributes like `member`, `first_order`, or `courier`.  
- **Item c and y:** Rules are inferred from exclusion in R08, but other conditions (e.g., `member` or `courier`) may influence their inclusion.  

#### Cited Evidence
- **Trajectory R08:** Failed task due to inclusion of `c` (birthday card) and `y` (coaster) when `birthday` and `gift_wrap` were `false`.  
- **Step 2:** Packed `c` despite `birthday` being `false`.  
- **Step 1:** Packed `y` despite `gift_wrap` being `false`.  

This skill preserves alternative explanations for untested scenarios and avoids assumptions beyond the provided evidence.
