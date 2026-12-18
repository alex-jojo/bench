# Gift Box Packing for Birthday and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack the required items for a gift box when both `birthday` and `gift_wrap` attributes are true, and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Verify `gift_wrap` and `birthday` attributes are true.
2. Pack core gift wrap items (a, b, f) using the `pack-a-b-f-for-gift-wrap` skill.
3. Add birthday card (c) due to `birthday` being true.
4. Include brand sticker (x) due to `courier` being true.
5. Seal the box after confirming exactly these items are included and no extras are present.

## Retrieved Lessons
- **Core Gift Wrap Items**: When `gift_wrap` is true, pack `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad) as per `pack-a-b-f-for-gift-wrap`.
- **Birthday Card**: When `birthday` is true, include `c` (Birthday card) as seen in `multi-select-gb10-r01`.
- **Brand Sticker**: When `courier` is true, include `x` (Brand sticker) as per `multi-select-gb10-r01`.

## Execution Checklist
- **Check Attributes**: Confirm `gift_wrap`, `birthday`, and `courier` are all true.
- **Pack Core Items**: Use `pack(a)`, `pack(b)`, `pack(f)` to add Tea, Cookies, and Extra cushioning pad.
- **Add Birthday Card**: Use `pack(c)` to include the Birthday card.
- **Include Brand Sticker**: Use `pack(x)` to add the Brand sticker due to courier delivery.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly `a`, `b`, `c`, `f`, and `x` with no extras.

## Cautions
- **Avoid Extra Items**: Ensure no additional items (e.g., `d`, `e`, `y`) are included unless explicitly required by other attributes.
- **Attribute Dependencies**: This skill assumes `gift_wrap`, `birthday`, and `courier` are all true. Adjustments may be needed for different attribute combinations.
- **No Conflicts**: The current profile does not indicate conflicts between attributes, so proceed with the listed items.

Current observations and environment feedback always override this skill.