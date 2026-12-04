---
name: multi-select-ol12-r06
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Sections a, b, d, and f** are **always required** when their corresponding fields (position, start_date, contact details, handover method/date, access slot) are present in the work order. These were correctly included in the draft (R06) and rewarded with 1 point each.
- **Section x (referral_code)** is **not required** when `support_requested` is false and `cross_city_move` is false, even if a referral code exists in the reference data. The attempt to include section x in R06 earned 0 reward, indicating exclusion under these conditions.

**Unresolved Alternatives:**
- **Section x** might be conditionally required if `support_requested` is true or `cross_city_move` is true, but this remains untested in the provided trajectory. The evidence only rules out its inclusion when both flags are false.
- **Section e (relocation details)** or **section c (benefit information)** might be required under other conditions (e.g., `cross_city_move` or `company_equipment`), but their absence in R06’s draft is unconfirmed due to incomplete historical records.

**Applicability:**
- Use the above rules for work orders with `support_requested=false` and `cross_city_move=false`. For other flag combinations, test conditional inclusions (e.g., check if `company_equipment=true` triggers equipment-related sections). 

**Citations:**
- R06: Sections a, b, d, f were rewarded (1 point each), confirming their necessity. Section x was unrewarded (0), confirming exclusion under `support_requested=false` and `cross_city_move=false`.
