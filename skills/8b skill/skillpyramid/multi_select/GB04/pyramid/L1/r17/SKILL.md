---
name: multi-select-gb04-r17
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Inclusion

#### Applicability Rules
- **Item `f` (Extra cushioning pad)**: Required **if** `courier` is true.  
  *Evidence*: In trajectory R17, `courier` is true, and `f` was included in the sealed box.  

- **Item `a` (Tea) and `b` (Cookies)**: Required **if** `member` is true.  
  *Evidence*: In R17, `member` is true, and `a`/`b` were included.  

- **Item `d` (Tasting sample)**: Required **if** `first_order` is true.  
  *Evidence*: In R17, `first_order` is true, and `d` was included.  

- **Item `e` (Decorative ribbon)**: **Not required** when `gift_wrap` is true in this profile.  
  *Evidence*: In R17, `gift_wrap` is true, but `e` was excluded from the sealed box.  

- **Items `c` (Birthday card), `x` (Brand sticker), `y` (Coaster)**: **No evidence** of inclusion or exclusion in this profile.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional item inclusion logic]
2. **Pack items** as determined by the shared skill's logic for all applicable items.  
3. **Seal** the box only after confirming it contains exactly the required items (no extra or missing units).  

#### Unresolved Uncertainty
- Rules for `c`, `x`, and `y` remain untested due to insufficient data.  
- The exclusion of `e` in R17 may depend on specific attribute combinations not captured in the provided data.  

#### Cited Evidence
- **Trajectory R17**: `first_order` and `member` are true, and the sealed box includes `a`, `b`, `d`, and `f`. `e` is excluded despite `gift_wrap` being true.
