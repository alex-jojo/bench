# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the order based on the customer's profile attributes.

## Possible Strategies
1. **Evaluate each shelf item** against the order's attributes (birthday, member, first_order, gift_wrap, courier).
2. **Determine required items** based on the policy that each item may be required by up to two attributes.
3. **Pack exactly one unit** of each required item.
4. **Seal the box** when the box contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **Birthday** (true): Requires a birthday card (item c).
- **Gift wrapping** (true): Requires a decorative ribbon (item e) and possibly a coaster (item y).
- **Courier** (true) and **First order** (true): Requires a tasting sample (item d) and extra cushioning pad (item f).
- **Member** (true): Requires a brand sticker (item x).
- **First order** (true): Requires tea (item a) and cookies (item b).

## Execution Checklist
- Check the order attributes: birthday, member, first_order, gift_wrap, courier.
- For each shelf item, determine if it is required based on the attributes.
- Pack exactly one unit of each required item.
- Seal the box when the box contains exactly one unit of each required item and no other items.

## Cautions
- Only pack items that are required by the order attributes.
- Avoid adding unneeded items or extra copies.
- Ensure the box is sealed only when it contains exactly one unit of each required item.
- Current observations and environment feedback always override this skill.