

```markdown
# Gift Packing Skill for Order Attributes

## Application Procedure
1. **Determine required items** based on the order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. **Pack** items that meet the required conditions.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Conditional Rules

### a (Tea)
- Required if:
  - `member` is true.
  - `birthday` and `gift_wrap` are both true.
  - `first_order` and `courier` are both true.
  - `first_order` and `member` are both true.
  - `first_order`, `gift_wrap`, and `courier` are all true.

### b (Cookies)
- Required if:
  - `member` is true.
  - `birthday` and `gift_wrap` are both true.
  - `first_order` and `courier` are both true.
  - `first_order` and `member` are both true.
  - `first_order`, `gift_wrap`, and `courier` are all true.

### c (Birthday card)
- Required if:
  - `birthday` is true.
  - **Uncertain** if required when `gift_wrap` is false (e.g., in R03, `birthday` is true but `c` is not included despite `gift_wrap` being false).

### d (Tasting sample)
- Required if:
  - `courier` is true.
  - `gift_wrap` and `courier` are both true.
  - **Uncertain** if required when `gift_wrap` is true but `courier` is false (e.g., in R05, `courier` is true but `d` is not required).

### e (Decorative ribbon)
- Required if:
  - `gift_wrap` is true.
  - **Uncertain** if required when `gift_wrap` is false (e.g., in R01, `gift_wrap` is false but `e` is never required).

### f (Extra cushioning pad)
- Required if:
  - `courier` is true.
  - `gift_wrap` is true.
  - `first_order` and `courier` are both true.
  - `first_order` and `gift_wrap` are both true.

### x (Brand sticker)
- Required if:
  - `member` and `first_order` are both true.
  - **Uncertain** if required when `member` is true but `first_order` is false (e.g., in R19, `member` is true but `x` is not included).

### y (Coaster)
- Required if:
  - `first_order` is true.
  - `courier` is true.
  - `gift_wrap` is true.
  - **Uncertain** if required when `first_order` is false but `courier` or `gift_wrap` is true (e.g., in R10, `gift_wrap` is true but `y` is not included).

## Unresolved Cases
- **c (Birthday card)**: Required when `birthday` is true, but its inclusion may depend on `gift_wrap` or other attributes not observed in this case.
- **d (Tasting sample)**: Required when `courier` is true, but its inclusion may depend on `gift_wrap` or other attributes not observed in this case.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true, but its inclusion may depend on `gift_wrap` or other attributes not observed in this case.
- **x (Brand sticker)**: Required when `member` and `first_order` are both true, but its inclusion may depend on `gift_wrap` or other attributes not observed in this case.
- **y (Coaster)**: Required when `first_order`, `courier`, or `gift_wrap` is true, but its inclusion may depend on untested conditions.

## Notes
- Items cannot be removed once packed.
- The box must contain exactly one unit of each required item and no others to seal.
- Conflicts in rules are resolved by checking if they apply under different conditions. If not, uncertainty remains.
```