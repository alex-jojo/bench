

```markdown
# Gift Packing Skill

## Applicability
- **c**: Required when `birthday` is true.
- **a**: Required when `gift_wrap` is true.
- **b**: Required when `gift_wrap` is true.
- **d**: Required when `gift_wrap` is true.
- **f**: Required when `gift_wrap` is true.
- **e**: Required when `gift_wrap` is true and `courier` is false.
- **x**: Required when `member` is true and `gift_wrap` is true. (Unresolved: included in some cases without these conditions.)
- **y**: Never required.

## Packing and Sealing Procedure
1. **Check `birthday`**: If true, pack `c`.
2. **Check `gift_wrap`**: If true, pack `a`, `b`, `d`, `f`.
3. **Check `courier`**: If `gift_wrap` is true and `courier` is false, pack `e`.
4. **Check `member`**: If true and `gift_wrap` is true, pack `x`.
5. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **x** (Brand sticker): Included in some cases without `member` or `gift_wrap` conditions. Further data is needed to confirm a definitive rule.
- **e** (Decorative ribbon): Included in cases where `courier` is false, but not always when `gift_wrap` is true.
```