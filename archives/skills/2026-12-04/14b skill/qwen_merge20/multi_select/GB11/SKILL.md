

```markdown
# Gift Box Packing Skill for GB11

## Application Procedure

1. **Check Order Attributes**: Confirm the values of `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` from the order slip.
2. **Pack Required Items**:
   - **Always Required**:
     - `a` (Tea) and `b` (Cookies) if `first_order` is true or `member` is true.
     - `d` (Tasting sample) if `first_order` is true or `courier` is true.
     - `f` (Extra cushioning pad) if `courier` is true.
   - **Conditionally Required**:
     - `c` (Birthday card) if `birthday` is true.
     - `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Exclude Unneeded Items**:
   - Avoid `x` (Brand sticker) if `member` is false or `gift_wrap` is false.
   - Avoid `y` (Coaster) if `gift_wrap` is false.
4. **Seal the Box**:
   - Only after packing exactly one unit of each required item (no duplicates, no missing items).
   - Ensure no unneeded items (e.g., `e` when `gift_wrap` is false) are included.

---

## Conditional Rules

| Item | Required When | Excluded When | Notes |
|------|----------------|----------------|-------|
| `a` (Tea) | `first_order` or `member` is true | N/A | Confirmed by R01, R04, R05, R13 |
| `b` (Cookies) | `first_order` or `member` is true | N/A | Confirmed by R01, R04, R05, R13 |
| `c` (Birthday card) | `birthday` is true | `gift_wrap` is false | Confirmed by R03, R09, R10, R15 |
| `d` (Tasting sample) | `first_order` or `courier` is true | N/A | Confirmed by R01, R04, R05, R13 |
| `e` (Decorative ribbon) | `gift_wrap` is true | `gift_wrap` is false | Confirmed by R03, R06, R09, R10 |
| `f` (Extra cushioning pad) | `courier` is true | N/A | Confirmed by R01, R05, R13 |
| `x` (Brand sticker) | `member` is true and `gift_wrap` is true | `member` is false or `gift_wrap` is false | Confirmed by R01, R06 |
| `y` (Coaster) | N/A | `gift_wrap` is false | Confirmed by R03, R06 |

---

## Unresolved Cases

- **Item `x` (Brand sticker)**: Uncertainty about inclusion when `member` is true but `gift_wrap` is false (R01 vs. R06).
- **Items `a` and `b`**: Are they always required for `first_order` or `member`, or are there exceptions (e.g., R18 excludes `a` when `courier` is true)?
- **Item `d`**: Could it be required for `courier` alone, or is `first_order` a stronger condition (R04 vs. R13)?
- **Item `e`**: Could it be required for `birthday` or `member` in addition to `gift_wrap` (R15)?
- **Items `c` and `y`**: No evidence of inclusion under `first_order` or `courier` (R01, R03, R17).

---

## Notes

- **Task Failure Examples**:
  - Including `x` (Brand sticker) when `member` is false (R01) or `gift_wrap` is false (R06).
  - Missing `c` (Birthday card) when `birthday` is true (R09).
  - Including `e` (Decorative ribbon) when `gift_wrap` is false (R06).
- **Reward Confirmation**:
  - First successful pack of `a`, `b`, `d`, `f`, `c`, or `e` earns 1 point (R01, R05, R10).
  - Unneeded items (e.g., `x`, `y`, `e` when `gift_wrap` is false) earn 0 points (R01, R06, R03).
- **Sealing**:
  - Only allowed when the box contains exactly the required items (no extras, no omissions) and `status` is `open`.

---
```