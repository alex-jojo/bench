# Gift Box Packing Based on Order Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday: true` and `first_order: true`, and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the order attributes (birthday, first_order, member, courier, gift_wrap) to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **Birthday card (c):** Required when `birthday` is true (as confirmed in the profile).
- **Extra cushioning pad (f):** Required when `first_order` is true (as confirmed in the profile).
- **Tea (a) and Cookies (b):** Not required because `member` is false.
- **Tasting sample (d), Decorative ribbon (e), Brand sticker (x), Coaster (y):** Not required in this profile.
- **Policy constraints:** No extra items may be added, and sealing is restricted to exact one-unit per required item.

## Execution Checklist
1. **Check shelf items against attributes:**
   - `birthday: true` → **Birthday card (c)** is required.
   - `first_order: true` → **Extra cushioning pad (f)** is required.
   - `member: false` → `Tea (a)` and `Cookies (b)` are not required.
   - `courier: false` → `Tasting sample (d)`, `Decorative ribbon (e)`, `Brand sticker (x)`, and `Coaster (y)` are not required.

2. **Pack required items:**
   - Call `pack("c")` to add one unit of the Birthday card.
   - Call `pack("f")` to add one unit of the Extra cushioning pad.

3. **Seal the box:**
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (c and f) and no other items.

## Cautions
- **Do not add unneeded items:** Ensure no extra copies of items like `Tea (a)`, `Cookies (b)`, `Tasting sample (d)`, etc., are packed.
- **Verify attribute combinations:** Double-check that the required items are determined solely by the current profile attributes (`birthday: true`, `first_order: true`).
- **Sealing condition:** Only seal when the box contains exactly one unit of each required item and no others. Failing this will result in a failed task.
- **Policy adherence:** Items are packed based on explicit attribute conditions, and no item can be removed after packing.

Current observations and environment feedback always override this skill.