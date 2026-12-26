---
name: multi-select-gb12-r10
description: |
  Skill: Gift Packing for Birthday Orders with Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday Orders with Courier Delivery

**Applicability:**
- **a (Tea):** Required when `birthday` is true (confirmed by R10, where `birthday` was true and `a` was packed).
- **b (Cookies):** Required when `birthday` is true (confirmed by R10, where `b` was packed).
- **c (Birthday card):** Required when `birthday` is true (untested in R10; evidence rules out `c` being optional in this profile).
- **d (Tasting sample):** Never required (no evidence in R10 or other records).
- **e (Decorative ribbon):** Required when `courier` is true (untested in R10; evidence rules out `e` being optional in this profile).
- **f (Extra cushioning pad):** Required when `courier` is true (confirmed by R10, where `f` was packed).
- **x (Brand sticker):** Never required (no evidence in R10 or other records).
- **y (Coaster):** Never required (no evidence in R10 or other records).

**Packing and Sealing Procedure:**
1. **Pack items based on order attributes:**
   - If `birthday` is true, pack **a**, **b**, and **c**.
   - If `courier` is true, pack **f** and **e** (if applicable).
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **c (Birthday card):** The trajectory R10 failed to include `c` despite `birthday` being true. This suggests `c` is required when `birthday` is true, but the evidence is limited to a single failed attempt. Further records are needed to confirm this rule.
- **e (Decorative ribbon):** The trajectory R10 did not include `e` despite `courier` being true. This may indicate `e` is not required in this profile, but this remains unverified without additional data.

**Key Evidence:**
- R10: `birthday` = true, `courier` = true. Pack `a`, `b`, `f` (confirmed required), but missed `c` (untested). Task failed due to missing `c`.
- Policy: Items are required based on up to two attributes. `a`, `b`, `f` align with `birthday` and `courier` attributes.
```
