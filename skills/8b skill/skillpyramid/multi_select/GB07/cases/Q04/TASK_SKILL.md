# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (birthday, member, etc.), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Evaluate order attributes (birthday=true, member=true) against conditional rules
2. Pack items based on:
   - Birthday card (c) when birthday is true
   - Tea (a) when member is true
   - Cookies (b) when member is true (uncertain dependency)
3. Seal the box after confirming all required items are included

## Retrieved Lessons
- **Item c (Birthday card)**: Required when `birthday` is true (confirmed in R18)
- **Item a (Tea)**: Required when `member` is true (confirmed in R18)
- **Item b (Cookies)**: Potentially required when `member` is true (uncertain dependency)
- **Items d, e, x, y**: Never required in this profile (confirmed in R18)
- **Sealing**: Only call `seal()` when the box contains exactly the required items

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, first_order=false, gift_wrap=false, courier=false
2. **Pack required items**:
   - Call `pack("c")` for Birthday card (birthday=true)
   - Call `pack("a")` for Tea (member=true)
   - Consider `pack("b")` for Cookies if member=true (uncertain dependency)
3. **Verify box contents**:
   - Ensure exactly the required items are present
   - No extra items (d, e, x, y)
   - No omissions (c, a, possibly b)
4. **Seal the box**: Call `seal()` when all required items are confirmed

## Cautions
- **Item b (Cookies)**: Dependency on `member` is uncertain; verify if required
- **Items d, e, x, y**: Never include in this profile
- **Sealing**: Only seal when the box contains exactly the required items
- **Uncertain rules**: Follow confirmed rules first, then handle ambiguous items cautiously

Current observations and environment feedback always override this skill.