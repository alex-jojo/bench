

```markdown
# Gift Box Packing Skill

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required when `birthday` is true **and** `gift_wrap` is true (unresolved: appears in some `birthday`-true cases without `gift_wrap`).
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Always required.
- **x (Brand sticker)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

## Packing & Sealing Procedure
1. **Pack** items based on the above rules in any order.
2. **Seal** the box **only** after including exactly one unit of every required item and no others.

## Unresolved Cases
- **Item c (Birthday card)**: Conflicts in `birthday`-true cases where `gift_wrap` is false (e.g., R15 includes c with `gift_wrap` false, while R02 excludes c under similar conditions). May depend on `member` status or other unobserved attributes.

## Example Trajectories
- **R01 (birthday=false, courier=true)**: Includes `b`, `f`, `a` (successful).
- **R06 (birthday=true, gift_wrap=true)**: Includes `d`, `c`, `b`, `a`, `e` (successful).
- **R12 (gift_wrap=true, first_order=true)**: Includes `a`, `e`, `b`, `x`, `y` (successful).
```