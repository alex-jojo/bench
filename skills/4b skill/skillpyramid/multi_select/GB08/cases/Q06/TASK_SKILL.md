# Gift Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a member with gift wrap enabled, based on fixed policy rules.

## Possible Strategies
- Identify required items based on member status and gift wrap attributes
- Include items associated with gift wrapping (ribbon, cushioning)
- Add member-specific items (brand sticker)
- Exclude items not required by policy

## Retrieved Lessons
- Member status (true) requires brand sticker (x)
- Gift wrap (true) requires decorative ribbon (e) and cushioning pad (f)
- Birthday card (c) is not required as birthday is false
- Other items (a, b, d, y) are not required by policy

## Execution Checklist
- [ ] Pack decorative ribbon (e) for gift wrapping
- [ ] Pack extra cushioning pad (f) for gift wrapping
- [ ] Pack brand sticker (x) for member status
- [ ] Pack tea (a) for member status
- [ ] Pack cookies (b) for member status
- [ ] Seal box after adding all required items

## Cautions
- Do not add items not required by policy
- Ensure exactly one unit of each required item
- Only use items present on the shelf
- Verify that the box contains no extra items
- Reserve one call for sealing