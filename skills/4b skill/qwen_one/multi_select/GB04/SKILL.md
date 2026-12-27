

```markdown
# Gift Packing Skill

## Applicability
- **c**: Required if `birthday` is true.
- **b**: Always required.
- **f**: Required if `gift_wrap` is true.
- **y**: Required if `gift_wrap` is true.
- **x**: Required if `member` is true.
- **d**: Required if `birthday` is true and `gift_wrap` is true.
- **e**: Required if `birthday` is true and `gift_wrap` is true.
- **a**: Required if `gift_wrap` is true (with exceptions in some cases).

## Packing and Sealing Procedure
1. **Pack `c`** if the order has `birthday: true`.
2. **Pack `b`** always.
3. **Pack `f`** if `gift_wrap: true`.
4. **Pack `y`** if `gift_wrap: true`.
5. **Pack `x`** if `member: true`.
6. **Pack `d` and `e`** if both `birthday: true` and `gift_wrap: true`.
7. **Pack `a`** if `gift_wrap: true` (with exceptions noted).

## Unresolved Uncertainty
- **a** (Tea) is sometimes included when `gift_wrap: true` but not always (e.g., R06). Further data is needed to resolve this ambiguity.
- **x** (Brand sticker) is included in some cases with `gift_wrap: true` and `member: false` (e.g., R08), suggesting additional conditions may apply.

## Tool Calls
- `pack("c")` when `birthday: true`
- `pack("b")` always
- `pack("f")` when `gift_wrap: true`
- `pack("y")` when `gift_wrap: true`
- `pack("x")` when `member: true`
- `pack("d")` and `pack("e")` when `birthday: true` and `gift_wrap: true`
- `pack("a")` when `gift_wrap: true`

## Sealing
Call `seal()` only after all required items are packed once, with no extra items. Ensure the box contains exactly one unit of each required item.
```