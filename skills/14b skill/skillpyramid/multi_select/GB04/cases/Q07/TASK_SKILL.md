# Gift Box Packing for Profile-09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to fixed policy rules for orders with `birthday: true`, `gift_wrap: true`, and `member: true` attributes, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use atomic skill `include-birthday-card-when-birthday-true` to conditionally include item `c` (Birthday card)
2. Pack item `e` (Decorative ribbon) when `gift_wrap` is true
3. Pack item `a` (Tea) when `first_order` is false
4. Pack item `b` (Cookies) when `member` is true
5. Seal box only when all required items are included with no duplicates

## Retrieved Lessons
- From multi-select-gb04-r08: Birthday card inclusion is strictly conditional on `birthday: true`
- From multi-select-gb04-r15: Member attribute triggers cookies (b) and gift wrap (e) triggers ribbon
- From multi-select-gb04-r02: Tea (a) is required when `first_order` is false

## Execution Checklist
1. Confirm `birthday: true` → include item `c` (Birthday card)
2. Confirm `gift_wrap: true` → include item `e` (Decorative ribbon)
3. Confirm `first_order: false` → include item `a` (Tea)
4. Confirm `member: true` → include item `b` (Cookies)
5. Verify no other items (d, f, x, y) are required by current attributes
6. Use `pack(item)` for each required item (c, e, a, b)
7. Call `seal()` only when exactly four unique items are present with no duplicates

## Cautions
- Never include items not explicitly required by attributes (d, f, x, y)
- Ensure only one unit of each required item is packed
- Do not modify packing logic based on historical examples outside current attributes
- Always validate attribute values from current observation before packing

Current observations and environment feedback always override this skill.