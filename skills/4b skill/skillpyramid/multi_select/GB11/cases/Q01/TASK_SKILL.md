# Gift Box Packing and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item based on the order profile and seal the box when complete.

## Possible Strategies
1. Evaluate order attributes to determine required items.
2. Pack one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **multi-select-gb11-r08**: Items are required based on `first_order` and `gift_wrap` attributes. If `first_order` is true, pack `a` (Tea) and `b` (Cookies). If `gift_wrap` is true, pack `d` (Tasting sample) and `e` (Decorative ribbon).
- **multi-select-gb11-r12**: Items are required based on `first_order`, `courier`, and `gift_wrap` attributes. If `first_order` is true, pack `a`, `b`, and `d`. If `courier` is true, pack `f` (Extra cushioning pad). If `gift_wrap` is true, pack `c`, `e`, and `x` (Brand sticker).
- **multi-select-gb11-r16**: Items are required based on `first_order` and `gift_wrap` attributes. If `first_order` is true, pack `a`, `b`, and `d`. If `gift_wrap` is true, pack `e` (Decorative ribbon).

## Execution Checklist
1. **Check attributes**: 
   - If `first_order` is true, pack `a` (Tea) and `b` (Cookies).
   - If `gift_wrap` is true, pack `d` (Tasting sample) and `e` (Decorative ribbon).
   - If `courier` is true, pack `f` (Extra cushioning pad).
   - If `birthday` is true, pack `c` (Birthday card).
   - If `member` is true, pack `x` (Brand sticker).
   - If `courier` is true, pack `y` (Coaster).
2. **Pack items**: Use `pack(item)` for each required item.
3. **Seal box**: Call `seal()` only when the box contains exactly one unit of each required item and no other items.

## Cautions
- **No required items**: If none of the attributes are true, no items are required. The box should be sealed empty.
- **Attribute dependencies**: Items may be required by multiple attributes (e.g., `gift_wrap` and `courier` could both influence packing).
- **Policy constraints**: Each item is required by at most two attributes. Do not pack items based on unobserved attributes.
- **Sealing rules**: Sealing must occur only after all required items are packed once and no extras are added. Extra packs or premature sealing result in task failure.