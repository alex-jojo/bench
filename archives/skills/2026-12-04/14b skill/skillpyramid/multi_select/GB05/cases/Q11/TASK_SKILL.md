# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items determined by order attributes including courier, gift wrap, and membership status, ensuring exactly one unit of each required item is included.

## Possible Strategies
Evaluate each shelf item against order attributes to determine inclusion, pack required items once, and seal when complete. Use conditional logic for standard gift items (c, e, f) and profile-specific items (x, y).

## Retrieved Lessons
- conditional-gift-item-inclusion: Standard gift item inclusion based on order attributes (items c, e, f)
- multi-select-gb05-r01: Profile-specific item inclusion for members (item x) and gift wrapping (item y)
- multi-select-gb05-r05: Conditional inclusion of non-standard items based on first_order and gift_wrap attributes

## Execution Checklist
1. Evaluate standard gift items:
   - Include e (Decorative ribbon) if gift_wrap is true
   - Include f (Extra cushioning pad) if courier is true
   - Exclude c (Birthday card) since birthday is false

2. Evaluate profile-specific items:
   - Include x (Brand sticker) if member is true
   - Include y (Coaster) if gift_wrap is true

3. Exclude non-relevant items:
   - Do not include a (Tea), b (Cookies), d (Tasting sample) since first_order is false
   - Do not include other items not explicitly required by attributes

4. Pack each required item exactly once using pack(item) commands

5. Seal the box using seal() when all required items are present and no extras

## Cautions
- Strictly follow packing policy rules to avoid adding unneeded items
- Ensure exactly one unit of each required item is present
- Verify that no items are included unless explicitly required by attributes
- Confirm that member status and gift_wrap attributes are correctly applied to x and y items

Current observations and environment feedback always override this skill.