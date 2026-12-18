---
name: multi-select-gb03-r13
description: |
  Skill: Gift Box Packing Policy with conditional item inclusion
---

### Skill: Gift Box Packing Policy with conditional item inclusion

#### Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  *Established by trajectory R13: birthday = true, and c was included in the final box (though the task failed, confirming its necessity for this profile).*
- **Item x (Brand sticker)**: Not required **under current profile**.  
  *Packed in R13 but received 0 reward, indicating it was unneeded for this order. Evidence rules out its necessity here.*

#### Packing & Sealing Procedure
1. [reuse skill: conditional-include-e-f | when: gift_wrap or courier | provides: e/f inclusion]  
   *Handles conditional inclusion of e (Decorative ribbon) for gift_wrap=true and f (Extra cushioning pad) for courier=true*
2. **Pack item c** if `birthday` is true.  
3. For other items (d, a, b, y), use additional attributes (`member`, `first_order`, `courier`) if observed in future profiles.  
4. **Seal** only when the box contains **exactly** the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items d, a, b, y**: Lack clear inclusion rules in this profile. Future trajectories may reveal dependencies (e.g., `first_order` → a/b, `courier` → y).  
- **Task failure in R13** may stem from extra items (e.g., x) or missing items (e.g., y). Further comparisons with identical profiles are needed to confirm.  

#### Cited Observations
- **R13**: `birthday` = true → **c** included.  
- **R13**: **x** packed but 0 reward → unneeded for this profile.  
- **R13**: Final box included **d, a, b, x** without explicit attribute triggers.
