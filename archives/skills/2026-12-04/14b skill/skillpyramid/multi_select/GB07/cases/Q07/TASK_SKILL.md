# Gift Box Packing for Courier + Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift boxes based on order attributes (courier and gift_wrap)

## Possible Strategies
1. Evaluate order attributes to determine required items
2. Pack exactly one unit of each required item
3. Seal the box when all required items are included

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Items should be included based on specific order attributes. For example:
  - `gift_wrap = true` → Decorative ribbon (e)
  - `courier = true` → Extra cushioning pad (f)
- **multi-select-gb07-r04**: When `member = true`, items a, b, d are included, but this is not applicable here as `member = false`
- **multi-select-gb07-r20**: Confirms `gift_wrap = true` requires e and `courier = true` requires f

## Execution Checklist
1. Check order attributes: confirm `gift_wrap = true` and `courier = true`
2. Pack item e (Decorative ribbon) exactly once
3. Pack item f (Extra cushioning pad) exactly once
4. Ensure no other items are packed (a, b, c, d, x, y are not required for this profile)
5. Call seal() when exactly two items (e and f) are in the box

## Cautions
- Do not include items unless explicitly required by active attributes
- Verify box contents before sealing to ensure no extraneous items
- This profile does not require items a, b, c, d, x, y despite some skills suggesting conditional inclusion under different attributes
- Always follow the fixed policy rather than assumptions from partial data

Current observations and environment feedback always override this skill.