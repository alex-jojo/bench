---
name: multi-select-gb06-r02
description: |
  Provisional Skill for Gift Box Packing with Reused First-Order Handling
---

### Provisional Skill for Gift Box Packing

**Applicability Rules (based on R02):**  
- **e (Decorative ribbon):** Included when `gift_wrap` is **true** (observed in R02).  
- **d (Tasting sample):** Conditionally included via `conditional-first-order-items` when `first_order: true`.  
- **a (Tea) & b (Cookies):** Delegated to `conditional-first-order-items` for first-order inclusion.  
- **c (Birthday card):** Excluded when `birthday` is **false** (R02).  

**Procedure:**  
1. Pack **e** if `gift_wrap` is true.  
2. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]  
3. Exclude **c** if `birthday` is false.  
4. Seal the box after adding required items.  

**Unresolved Uncertainty:**  
- No evidence links **e** to `gift_wrap` beyond one example.  
- Original ambiguity about **d**'s attribute linkage persists but is now formally delegated.  
- No data confirms other items (f, x, y) in this profile.  

**Observation:**  
In R02, the successful box included **e, d, a, b** under conditions: `first_order=true`, `gift_wrap=true`. The inclusion of **d** is now explicitly tied to `first_order` via the reused skill.
