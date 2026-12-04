# Gift Box Packing for First-Time Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the inferred policy for first-time customers (first_order=true), ensuring exactly one unit of each required item is included before sealing.

## Possible Strategies
Based on historical patterns from similar profiles, first-time customers typically receive:
- Tea (item a)
- Cookies (item b)
- Tasting sample (item d)

These items were consistently packed in observed cases where first_order was true, even when other attributes like birthday or gift_wrap were false.

## Retrieved Lessons
- multi-select-gb04-r11: Demonstrated that first_order=true profiles often include items a, b, and d
- multi-select-gb04-r15: Confirmed that first_order=true triggers inclusion of items a and d
- multi-select-gb04-r16: Showed that when first_order=true, items a, b, and d were required regardless of other attributes

## Execution Checklist
1. Verify order attributes: Confirm first_order=true and other attributes (birthday, gift_wrap, etc.) are false
2. Pack one unit of item a (Tea)
3. Pack one unit of item b (Cookies)
4. Pack one unit of item d (Tasting sample)
5. Ensure no other items are packed (e.g., c, e, f, x, y)
6. Call seal() when all required items are included and no extraneous items remain

## Cautions
- Do not include item c (Birthday card) since birthday=false
- Do not include item e (Decorative ribbon) since gift_wrap=false
- Avoid adding items f, x, or y as they were not observed in first_order=true cases
- The exact policy rules for first_order are not explicitly defined - rely on observed patterns from historical data

Current observations and environment feedback always override this skill.