# Gift Box Packing Skill for Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift wrapping order and seal the box based on conditional attributes.

## Possible Strategies
1. Identify required items using conditional rules tied to `gift_wrap=true` and other order attributes.
2. Pack one unit of each required item.
3. Seal the box with no extra items.

## Retrieved Lessons
- **Item e (Decorative ribbon):** Required when `gift_wrap` is true (conditional-item-inclusion).
- **Item a (Tea):** Required when `member` is false or `first_order` is true (multi-select-gb01-r02).
- **Items c, f:** Excluded due to `birthday=false` and `courier=false`.
- **Items b, d, x, y:** Not required based on current attributes.

## Execution Checklist
- **Check `gift_wrap` status:** Confirm `gift_wrap=true` requires item e.
- **Check `member` status:** Confirm `member=false` requires item a.
- **Pack items:** Use `pack("a")` and `pack("e")` to add required items.
- **Seal box:** Call `seal()` after confirming exactly the required items are present.

## Cautions
- Avoid including items not explicitly required by attributes (e.g., `b`, `d`, `x`, `y`).
- Ensure no extra items are packed; only required items should be included.
- Verify `gift_wrap=true` and `member=false` conditions before packing.
Current observations and environment feedback always override this skill.