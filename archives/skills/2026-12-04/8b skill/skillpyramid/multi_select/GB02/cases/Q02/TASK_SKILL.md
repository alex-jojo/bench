# Gift Box Packing Logic for Birthday and First Order Profiles

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes, ensuring exactly one unit of each required item is included and the box is sealed correctly.

## Possible Strategies
1. Confirm order attributes: birthday: true, first_order: true
2. Apply always-required items (tea and cookies)
3. Add birthday-specific items (birthday card)
4. Include first_order bonus item (brand sticker)
5. Verify no extra items are added

## Retrieved Lessons
- Always include tea (a) and cookies (b) as base items
- Add birthday card (c) when birthday is true
- Include brand sticker (x) for first_order customers
- Avoid adding extra items not specified by attributes

## Execution Checklist
- Confirm `birthday` and `first_order` attributes are true
- Call `pack("a")` for Tea (always required)
- Call `pack("b")` for Cookies (always required)
- Call `pack("c")` for Birthday card (birthday: true)
- Call `pack("x")` for Brand sticker (first_order: true)
- Call `seal()` after confirming exactly these items are present

## Cautions
- Do not add items not specified by attributes
- Ensure exactly one unit of each required item is packed
- Reserve one call for sealing
- Verify no extra items are included in the box
- This skill assumes standard packing policy; adjust for different attribute combinations