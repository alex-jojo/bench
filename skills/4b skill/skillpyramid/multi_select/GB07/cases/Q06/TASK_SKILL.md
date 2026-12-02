# Gift Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a member with gift wrapping enabled, excluding birthday-related items.

## Possible Strategies
Use member status and gift wrapping requirement to determine required items. Include decorative ribbon for wrapping, brand sticker for member status, and cushioning pad for packaging. Exclude birthday card as birthday is false.

## Retrieved Lessons
- For members with gift wrap, include decorative ribbon (e) and brand sticker (x).
- Include cushioning pad (f) as a standard packaging item.
- Member status (true) and gift wrap (true) together require tea (a), cookies (b), ribbon (e), cushioning pad (f), and brand sticker (x).

## Execution Checklist
- Check that member status is true and gift wrap is true.
- Pack tea (a) for member status.
- Pack cookies (b) for member status.
- Pack decorative ribbon (e) for gift wrapping.
- Pack extra cushioning pad (f) for standard packaging.
- Pack brand sticker (x) for member status.
- Ensure no other items are added.
- Call seal() when box contains exactly one unit of each required item (a, b, e, f, x).

## Cautions
- Do not include birthday card (c) as birthday is false.
- Verify that no extra items are added beyond the required ones.
- Ensure the box is sealed only when it contains exactly the required items.
Current observations and environment feedback always override this skill.