

```markdown
# Gift-Packing Skill for GB07

## Applicability Rules

### Always Required Items
- **e (Decorative ribbon)**: Required when `gift_wrap` is **true** (confirmed in R02, R07, R13, R17, R20).
- **f (Extra cushioning pad)**: Required when `courier` is **true** (confirmed in R01, R03, R07, R16, R20).
- **c (Birthday card)**: Required when `birthday` is **true** (confirmed in R02, R12, R16, R18; absence causes task failure).

### Conditional Requirements
- **a (Tea) and b (Cookies)**: Likely required when **`member` is true** or **`first_order` is true** (observed in R01, R04, R08, R11, R18, R19).  
  - **Uncertainty**: No definitive rule confirms whether these items are required under **both** conditions or **either**.  
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: **Not required** in observed cases where they were packed without reward (R05, R09, R12, R14, R19).  
  - **Uncertainty**: No evidence confirms they are ever required under other conditions (e.g., `gift_wrap` = true or `member` = true).

### Exclusions
- **Avoid** packing **d (Tasting sample)**, **x (Brand sticker)**, or **y (Coaster)** unless explicit attributes (not tested in current data) mandate them.

---

## Packing and Sealing Procedure

1. **Pack required items** based on order attributes:
   - Include **e (Decorative ribbon)** if `gift_wrap` is **true**.
   - Include **f (Extra cushioning pad)** if `courier` is **true**.
   - Include **c (Birthday card)** if `birthday` is **true**.
   - Include **a (Tea)** and **b (Cookies)** if **`member` is true** or **`first_order` is true** (choose based on observed attributes).
2. **Avoid** packing **d, x, y** unless additional attributes (not tested here) are known to require them.
3. **Seal the box** only when:
   - Exactly one unit of each required item is present.
   - No unneeded items (e.g., d, x, y) are included.

---

## Unresolved Uncertainties

- **a (Tea) and b (Cookies)**: Their inclusion may depend on **`member`**, **`first_order`**, or both. No single rule confirms their dependency.
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: No evidence confirms they are ever required under any tested attributes.
- **Item f (Extra cushioning pad)**: Confirmed for `courier` = true, but untested whether it is required **only** under this condition.
- **Item c (Birthday card)**: Observed to be required when `birthday` = true, but untested whether it is required **only** under this condition.

---

## Notes

- **Task failure** in episodes (e.g., R05, R12) often resulted from **including unneeded items** (d, x, y) or **omitting required items** (c, e, f).
- This skill is **provisional** and derived from **single-episode data**. Further testing is needed to confirm conditional rules for `a`, `b`, and other items.
- Always verify the final box contents against the order attributes before sealing.
```