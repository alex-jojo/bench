# Gift Packing Based on Attribute Combinations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a framework for determining which items to pack based on combinations of order attributes (gift_wrap: true, birthday: false, member: false, first_order: false, courier: false), adhering to the policy of using up to two attributes per item.

## Possible Strategies
1. Evaluate each shelf item against the current attributes to determine inclusion.
2. Pack items required by the policy (e.g., gift_wrap: true requires ribbon and cushioning pad).
3. Avoid packing items not required by any attribute combination.

## Retrieved Lessons
- **Profile-14 (multi-select-gb07-r14):** Requires ribbon (e) and cushioning pad (f) when gift_wrap is true. Brand sticker (x) is only required if member is true, which is false here.
- **Profile-25 (multi-select-gb07-r07):** Requires ribbon (e) and cushioning pad (f) when gift_wrap is true. Birthday card (c) is not required if birthday is false.
- **Policy:** Items are required based on up to two attributes; no items are removed once packed.

## Execution Checklist
1. **Check attributes:** gift_wrap is true, birthday is false, member is false, first_order is false, courier is false.
2. **Determine required items:**
   - **e (Decorative ribbon):** Required if gift_wrap is true.
   - **f (Extra cushioning pad):** Required if gift_wrap is true.
   - **x (Brand sticker):** Not required (member is false).
   - **c (Birthday card):** Not required (birthday is false).
   - **a (Tea), b (Cookies), d (Tasting sample), y (Coaster):** Not required by any attribute combination.
3. **Pack exactly one unit of each required item (e and f).**
4. **Seal the box only when it contains exactly one unit of each required item and no others.**

## Cautions
- Attribute combinations may vary; verify item inclusion against policy rules.
- Do not pack items not required by any attribute combination.
- Ensure no extra items are included beyond the required ones.
- Current environment feedback always overrides this skill.