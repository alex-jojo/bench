# Conditional Gift Packing for Member Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for gift wrap orders with member profiles, then seal the box.

## Possible Strategies
1. Use order attributes (gift_wrap=true, member=true) to determine required items
2. Pack items tied to gift_wrap and member attributes
3. Ensure no unneeded items are included
4. Seal when all required items are packed

## Retrieved Lessons
- Gift wrap requires decorative elements (e: Decorative ribbon, x: Brand sticker)
- Member profiles require branded items (x: Brand sticker, y: Coaster)
- Tasting samples (d) are required for members
- Birthday cards (c) are only needed if birthday=true (not applicable here)
- Avoid adding items not specified in the packing policy

## Execution Checklist
- Check order attributes: gift_wrap=true, member=true
- Pack exactly one unit of each required item:
  - e (Decorative ribbon) - required for gift_wrap
  - x (Brand sticker) - required for gift_wrap and member
  - d (Tasting sample) - required for member
  - y (Coaster) - required for member
- Confirm no unneeded items (a, b, c, f) are included
- Call seal() when box contains exactly [e, x, d, y]

## Cautions
- Do not add items not explicitly tied to gift_wrap or member attributes
- Verify all required items are included before sealing
- Avoid packing extra units or unneeded items
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.