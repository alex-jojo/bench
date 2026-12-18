# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes and execute packing with exact quantities.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack exactly one unit of each required item
3. Seal the box after verification

## Retrieved Lessons
- From gift-box-packing-rules: 
  - Decorative ribbon (e) is required for gift_wrap
  - Tasting sample (d) required for member
  - Cookies (b) required for gift_wrap
  - Tea (a) required for member
  - Brand sticker (x) required for member

## Execution Checklist
- Verify gift_wrap is true (current: yes)
- Pack decorative_ribbon (e)
- Verify member is true (current: yes)
- Pack tasting_sample (d)
- Pack cookies (b) due to gift_wrap
- Pack tea (a) due to member
- Pack brand_sticker (x) due to member
- Confirm no other items (like coaster y) are included
- Reserve one call to seal

## Cautions
- Do not include coaster (y) without explicit requirement
- Ensure exactly one unit of each required item
- Verify no extra items are packed
- Seal only after complete verification

Current observations and environment feedback always override this skill.