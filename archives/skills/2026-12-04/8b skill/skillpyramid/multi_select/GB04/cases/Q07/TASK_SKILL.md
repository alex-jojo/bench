# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Evaluate each shelf item against order attributes (birthday, member, gift_wrap) using conditional rules
2. Pack one unit of each required item based on attribute combinations
3. Seal the box only after confirming it contains exactly the required items

## Retrieved Lessons
- **Item 'a' (Tea)**: Required when `member` is true (current profile: true)
- **Item 'b' (Cookies)**: Required when `member` is true (current profile: true)
- **Item 'c' (Birthday card)**: Required when `birthday` is true (current profile: true)
- **Item 'e' (Decorative ribbon)**: Required when `gift_wrap` is true (current profile: true)
- **Items 'd', 'f', 'x', 'y'**: Not required based on current attribute values

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, gift_wrap=true, first_order=false, courier=false
2. **Pack required items**:
   - Call `pack('a')` for Tea (member=true)
   - Call `pack('b')` for Cookies (member=true)
   - Call `pack('c')` for Birthday card (birthday=true)
   - Call `pack('e')` for Decorative ribbon (gift_wrap=true)
3. **Verify box contents**: Ensure exactly ['a', 'b', 'c', 'e'] with one unit each
4. **Seal the box**: Call `seal()` when box contains only required items

## Cautions
- Avoid packing items not specified in the current attribute rules
- Ensure no extra units are added beyond one per required item
- Reserve one call to seal the box after confirming correct contents
- Current profile (birthday=true, gift_wrap=true, member=true) may require additional verification for edge cases

Current observations and environment feedback always override this skill.