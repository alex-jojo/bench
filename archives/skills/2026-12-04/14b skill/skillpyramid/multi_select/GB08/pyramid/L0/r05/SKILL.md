---
name: multi-select-gb08-r05
description: |
  Provisional Skill for Gift Packing
---

### Provisional Skill for Gift Packing

#### Applicability Rules
- **Item a (Tea)**: Required when `birthday` is true. Confirmed by reward in step 1 (R05-1) for first successful pack.
- **Item b (Cookies)**: Required when `birthday` is true. Confirmed by reward in step 5 (R05-5) for first successful pack.
- **Item c (Birthday card)**: **Untested possibility**. Not packed in this episode (R05), but `birthday` is true. Task failure may indicate omission, but no direct evidence confirms or rules out inclusion.
- **Item y (Coaster)**: Not required. Packed in R05-2 with 0 reward, suggesting it is unneeded.
- **Items d, e, f, x**: Not required. Packed in R05 with 0 rewards, indicating they were not needed for this profile.

#### Packing and Sealing Procedure
1. Pack **Tea (a)** and **Cookies (b)** first, as they are required for `birthday=true`.
2. Avoid packing **Coaster (y)**, **Tasting sample (d)**, **Decorative ribbon (e)**, or **Extra cushioning pad (f)** unless other attributes (e.g., `gift_wrap=true`) are present.
3. Seal the box **only** when it contains exactly one unit of **a** and **b**.

#### Unresolved Uncertainty
- **Item c (Birthday card)**: Whether it is required when `birthday=true` remains untested. The failure in R05 may indicate its omission, but no definitive rule can be derived from this single episode. Alternative explanations include the possibility that `gift_wrap` or `courier` attributes (both false here) could influence its inclusion.
