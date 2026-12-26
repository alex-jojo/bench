# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday and first-order purchase, then seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on order attributes (birthday, first_order).
2. Pack one unit of each required item.
3. Seal the box when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- Items required for birthday occasions (e.g., birthday card, decorative ribbon).
- Items required for first-order purchases (e.g., brand sticker, cushioning pad).
- Avoid packing unneeded items (e.g., tea, cookies, coaster).
- Items are required based on up to two attributes.

## Execution Checklist
- Check if "Birthday occasion" is true (yes) → include birthday card (c) and decorative ribbon (e).
- Check if "First order" is true (yes) → include brand sticker (x) and cushioning pad (f).
- Pack one unit of each required item: `pack("c")`, `pack("e")`, `pack("x")`, `pack("f")`.
- Confirm box contains exactly one unit of each required item.
- Call `seal()` when complete.

## Cautions
- Do not pack unneeded items (e.g., tea, cookies, coaster).
- Ensure no extra copies of required items are added.
- Only call `seal()` when the box meets the exact requirements.
- Current observations and environment feedback always override this skill.