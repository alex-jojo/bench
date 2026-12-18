---
name: multi-select-gb01-r03
description: |
  Gift Box Packing Rules with conditional item inclusion
---

### Skill: Gift Box Packing Rules with Conditional Item Inclusion

**Applicability Rules**  
- **a (Tea):** Always required.  
- **b (Cookies):** Required if `member` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **y (Coaster):** Required if `courier` is true.  

**Packing & Sealing Procedure**  
1. Always include **a (Tea)**.  
2. Include **b (Cookies)** if the customer is a member (`member` = true).  
3. Include **x (Brand sticker)** if the customer is a member (`member` = true).  
4. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card inclusion]  
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon inclusion]  
6. [reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad inclusion]  
7. Include **y (Coaster)** only if `courier` = true.  
8. Seal the box only after confirming all required items are included and no extras are present.  

**Unresolved Uncertainty**  
- **d (Tasting sample):** No evidence determines its inclusion condition.  
- **Untested Possibility:** Could **d** be required for `first_order` or `courier`? Evidence from R03 (where `first_order` = false, `courier` = false) does not confirm or refute this.  

**Key Constraints from R03**  
- The failed attempt included **e, f, y** despite `gift_wrap`, `first_order`, and `courier` all being false, proving these items are **not required** under those conditions.  
- **a, b, x** were correctly included, aligning with their rules.  

**Citations**  
- Trajectory R03: Steps 1–7 show inclusion of **a, b, f, e, x, y** (incorrectly) and exclusion of **c, d**. The final `task_success` = false confirms the box was invalid.
