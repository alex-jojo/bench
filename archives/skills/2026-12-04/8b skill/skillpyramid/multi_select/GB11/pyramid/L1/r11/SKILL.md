---
name: multi-select-gb11-r11
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Reuse
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Reuse

#### Applicability Rules
- **Item `c` (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: In trajectory R11, `birthday` was true, and `c` was included in the sealed box.  
- **Item `e` (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In trajectory R11, `gift_wrap` was true, and `e` was included in the sealed box.  
- **Item `b` (Cookies)**: Required **if** `gift_wrap` is true.  
  *Evidence*: In trajectory R11, `gift_wrap` was true, and `b` was included in the sealed box.  
- **Item `a` (Tea)**: **Possibly** required **if** `gift_wrap` is true.  
  *Unresolved*: While `gift_wrap` was true in R11 and `a` was included, no other examples confirm or refute this rule.  
- **Items `d`, `f`, `x`, `y`**: **No clear rule** established.  
  *Unresolved*: These items were not included in R11, and no other examples are provided to determine their inclusion conditions.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion logic]
2. **Seal** the box only after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- The inclusion of `a` (Tea) under `gift_wrap` is untested.  
- Rules for `d`, `f`, `x`, and `y` remain unresolved without additional examples.  
- No evidence rules out the possibility that `a` might be required for other attributes (e.g., `member` or `first_order`).  

#### Cited Trajectory
- **R11**: Confirmed inclusion of `c`, `b`, `e`, and `a` under `birthday` = true and `gift_wrap` = true.
