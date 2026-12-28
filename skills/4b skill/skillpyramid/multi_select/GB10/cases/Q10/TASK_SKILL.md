# Gift Box Packing for Birthday, Member, and Courier Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday, member, and courier order, then seal the box.

## Possible Strategies
1. Identify required items based on order attributes: birthday (true), member (true), courier (true).
2. Pack one unit of each required item.
3. Seal the box after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- Birthday + Member Order Packing (multi-select-gb10-r05): Includes birthday card (c) and brand sticker (x).
- Gift Packing for Birthday and Courier Orders (multi-select-gb10-r19): Includes birthday card (c) and decorative ribbon (e).
- Gift Box Packing Policy for Order Attributes (multi-select-gb10-r18): Confirms items are selected based on up to two attributes.

## Execution Checklist
- Check order attributes: birthday (true), member (true), courier (true).
- Pack item c (Birthday card) - required for birthday.
- Pack item x (Brand sticker) - required for member.
- Pack item e (Decorative ribbon) - required for courier.
- Pack item y (Coaster) - required for courier.
- Pack item a (Tea) - required by birthday and member.
- Pack item b (Cookies) - required by birthday and member.
- Pack item d (Tasting sample) - required by birthday and member.
- Confirm box contains exactly one unit of each packed item.
- Call seal() when box is sealed.

## Cautions
- Do not add extra items not required by attributes.
- Ensure only one unit of each required item is packed.
- Current observations and environment feedback always override this skill.