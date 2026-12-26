# Gift Box Packing for Profile-12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The current profile has `birthday` true and `first_order` true.

## Possible Strategies
1. **Attribute-Based Selection**: Evaluate each shelf item against profile attributes (`birthday`, `first_order`, `gift_wrap`, `courier`, `member`) to determine required items.
2. **Policy Enforcement**: Use the fixed packing policy to ensure each item is required according to at most two attributes.
3. **Sealing Protocol**: Seal the box only after confirming it contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **multi-select-gb11-r08**: `first_order` true requires `a` (Tea) and `b` (Cookies). `gift_wrap` false excludes `d` (Tasting sample) and `e` (Decorative ribbon).
- **multi-select-gb11-r19**: `birthday` true requires `c` (Birthday card). `gift_wrap` false excludes `c`, `e`, and `x` (Brand sticker).
- **multi-select-gb11-r12**: `first_order` true requires `a`, `b`, and `d` (Tasting sample). `courier` false excludes `f` (Extra cushioning pad).

## Execution Checklist
1. **Check Attributes**:
   - `first_order` is true → pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
   - `birthday` is true → pack `c` (Birthday card).
   - `gift_wrap` is false → do not pack `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster).
   - `courier` is false → do not pack `f` (Extra cushioning pad).

2. **Pack Items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("c")` to add Birthday card.
   - Call `pack("d")` to add Tasting sample.

3. **Seal Box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (`a`, `b`, `c`, `d`) and no other items.

## Cautions
- **Avoid Extra Items**: Do not pack `e`, `x`, `y`, or `f` as they are unneeded under the current profile.
- **Sealing Timing**: Reserve the final call to `seal()` only after all required items are packed once and no extras are added.
- **Attribute Conflicts**: If `gift_wrap` or `courier` attributes change, re-evaluate item requirements.
- **Policy Consistency**: Ensure all items are required according to at most two attributes to avoid overpacking.

Current observations and environment feedback always override this skill.