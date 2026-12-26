# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a high-level framework for determining which gift items to pack based on order attributes and enforcing correct sealing procedures.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine inclusion.
2. Pack items required by at most two attributes.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute mappings**: 
  - `a (Tea)`: member, first_order, gift_wrap (invalid due to three attributes)
  - `b (Cookies)`: member, first_order, gift_wrap (invalid due to three attributes)
  - `c (Birthday card)`: birthday (valid)
  - `d (Tasting sample)`: gift_wrap, courier (valid)
  - `e (Decorative ribbon)`: gift_wrap (valid)
  - `f (Extra cushioning pad)`: courier (valid)
  - `x (Brand sticker)`: member, courier (valid)
  - `y (Coaster)`: courier (valid)

- **Policy constraints**: Items are required according to at most two attributes.

## Execution Checklist
1. **Check attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true.
2. **Identify required items**:
   - `c` (Birthday card) - required by `birthday`.
   - `d` (Tasting sample) - required by `gift_wrap` and `courier`.
   - `e` (Decorative ribbon) - required by `gift_wrap`.
   - `f` (Extra cushioning pad) - required by `courier`.
   - `x` (Brand sticker) - required by `member` and `courier`.
   - `y` (Coaster) - required by `courier`.
3. **Pack each required item once**:
   - `pack("c")`
   - `pack("d")`
   - `pack("e")`
   - `pack("f")`
   - `pack("x")`
   - `pack("y")`
4. **Seal the box**:
   - `seal()`

## Cautions
- Ensure no extra items are packed (e.g., `a` and `b` are excluded due to exceeding two attributes).
- Verify sealing occurs only after all required items are packed (no extras, no missing items).
- Current environment feedback always overrides this skill.