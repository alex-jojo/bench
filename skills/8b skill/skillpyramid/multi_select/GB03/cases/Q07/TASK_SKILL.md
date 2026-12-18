# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Analyze order attributes: birthday=true, gift_wrap=true, member=true, first_order=false, courier=false.
2. Apply conditional rules from historical patterns to identify required items.
3. Pack required items using `pack(item)` and seal the box with `seal()`.

## Retrieved Lessons
- **Birthday card (c)**: Required if `birthday` is true (confirmed by trajectory R13).
- **Decorative ribbon (e)**: Required if `gift_wrap` is true (explicit in R12 and R07).
- **Brand sticker (x)**: Unresolved in this profile; not included in R04 despite `member` being true.
- **Other items (a, b, d, f, y)**: Not required under current attribute combination.

## Execution Checklist
- **Check order attributes**: birthday, gift_wrap, member, first_order, courier.
- **Pack required items**:
  - `pack('c')` for birthday=true.
  - `pack('e')` for gift_wrap=true.
- **Avoid packing unneeded items** (a, b, d, f, x, y) unless explicit rules apply.
- **Seal the box** only after confirming it contains exactly the required items (no extras).

## Cautions
- Assumes conditional rules from historical patterns; may need adjustment for new attribute combinations.
- Avoid including items like `x` unless explicitly required by attribute conditions.
- Verify that no extraneous items are packed to ensure task_success.

Current observations and environment feedback always override this skill.