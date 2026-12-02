---
name: multi-select-gb03-r20
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea):** Required when `member` is true **or** `first_order` is true (observed in R20 where both are true).
- **b (Cookies):** Always required when `gift_wrap` is false (observed in R20 where `gift_wrap` is false).
- **c (Birthday card):** Required when `birthday` is true (untested; not included in R20 where `birthday` is false).
- **d (Tasting sample):** Required when `first_order` is true (observed in R20 where `first_order` is true).
- **e (Ribbon):** Required when `gift_wrap` is true (untested; not included in R20 where `gift_wrap` is false).
- **f (Cushioning pad):** Never required (no evidence in R20 or other trajectories).
- **x (Sticker):** Never required (no evidence in R20 or other trajectories).
- **y (Coaster):** Never required (no evidence in R20 or other trajectories).

## Packing & Sealing Procedure
1. Pack **a** if `member` is true or `first_order` is true.
2. Pack **b** if `gift_wrap` is false.
3. Pack **d** if `first_order` is true.
4. Avoid packing **c**, **e**, **f**, **x**, or **y** unless explicitly required by other attributes.
5. Seal only when the box contains exactly the required items (no extras, no omissions).

## Unresolved Uncertainty
- **c (Birthday card):** Could be required when `birthday` is true, but no confirmed examples exist.
- **e (Ribbon):** Could be required when `gift_wrap` is true, but no confirmed examples exist.
- **f, x, y:** No evidence supports their inclusion, but no definitive rules exclude them in all cases.

## Cited Evidence
- **R20:** Successful box contains **a**, **b**, **d** under `birthday=false`, `gift_wrap=false`, `first_order=true`, `member=true`. No steps penalized for incorrect items. 
- **Untested scenarios:** Rules for **c**, **e**, and other items remain unverified due to lack of conflicting or confirming trajectories.
```
