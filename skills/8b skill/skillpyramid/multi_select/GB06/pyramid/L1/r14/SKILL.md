---
name: multi-select-gb06-r14
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reused Decorative Ribbon Rule
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules:
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In this case, `birthday` is false, and `c` is absent. This aligns with the rule that `c` is included only when `birthday` is true.  
  *Unresolved:* No example where `birthday` is true exists to confirm this rule definitively.

- **Item `e` (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: `gift_wrap` is present | provides: e inclusion logic]  
  *Evidence:* Here, `gift_wrap` is false, and `e` is absent. This supports the hypothesis that `e` is included only when `gift_wrap` is true.  
  *Unresolved:* No example with `gift_wrap` true exists to confirm this rule.

- **Items `a` (Tea), `b` (Cookies), and `d` (Tasting sample):** Required **if** `first_order` is true **and** `member` is true.  
  *Evidence:* In this case, `first_order` and `member` are both true, and these items are included.  
  *Unresolved:* This rule is inferred from this single example; further testing is needed to confirm.

#### Packing and Sealing Procedure:
1. **Pack `d` (Tasting sample)** if `first_order` is true and `member` is true.  
2. **Pack `a` (Tea)** if `first_order` is true and `member` is true.  
3. **Pack `b` (Cookies)** if `first_order` is true and `member` is true.  
4. **Seal** the box only after including exactly these items (no extras, no omissions).  

#### Unresolved Uncertainty:
- **Items `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster):** Their inclusion conditions are not determined by this example. They may depend on other attributes (e.g., `courier` or `gift_wrap`), but no evidence is provided.  
- **Item `e` (Decorative ribbon):** While `gift_wrap` false excludes it here, `gift_wrap` true might require it. This remains untested.  

#### Cited Evidence:
- **Trajectory R14:** `birthday` = false, `member` = true, `first_order` = true, `gift_wrap` = false, `courier` = true. Final box contains `a`, `b`, `d`.  
- **Rule Exclusions:** No example shows `c` or `e` being included when their conditions are false, but this does not rule out other possibilities.
