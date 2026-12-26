---
name: multi-select-gb09-r15
description: |
  Gift Packing Skill for Profile-22 with Reused Courier Cushioning Rule
---

## Gift Packing Skill for Profile-22

### Applicability Rules
- **a (Tea)**: Required when `first_order` is true (confirmed in R15).
- **b (Cookies)**: Required when `member` is true (confirmed in R15).
- **d (Tasting sample)**: Required when `courier` is true (confirmed in R15).
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]
- **c (Birthday card)**: Untested; may depend on `birthday` (not observed in R15).
- **e (Decorative ribbon)**: Untested; may depend on `gift_wrap` (not observed in R15).
- **x (Brand sticker)**: Untested; may depend on `member` or `first_order` (not observed in R15).
- **y (Coaster)**: Untested; may depend on `courier` or `gift_wrap` (not observed in R15).

### Packing & Sealing Procedure
1. **Check order attributes**: Confirm `first_order`, `member`, `courier`, `birthday`, and `gift_wrap`.
2. **Pack required items**:
   - Add `b` (Cookies) if `member` is true.
   - Add `d` (Tasting sample) if `courier` is true.
   - Add `a` (Tea) if `first_order` is true.
3. **Seal** only after the box contains exactly the required items (no extras, no omissions).

### Unresolved Uncertainty
- **c (Birthday card)**: Not tested in R15; could be required if `birthday` is true (but `birthday` is false here).
- **e (Decorative ribbon)**: Not tested in R15; could be required if `gift_wrap` is true (but `gift_wrap` is false here).
- **x (Brand sticker)** and **y (Coaster)**: No evidence in R15; may depend on unobserved attribute combinations.

### Evidence Summary
- **R15**: Successful box included `f`, `b`, `a`, and `d` under `first_order=true`, `member=true`, `courier=true`, `birthday=false`, `gift_wrap=false`. No discrepancies in item counts. No failed attempts to compare against.  
- **Untested possibilities**: Items `c`, `e`, `x`, and `y` may depend on attributes not fully explored in this trajectory.
