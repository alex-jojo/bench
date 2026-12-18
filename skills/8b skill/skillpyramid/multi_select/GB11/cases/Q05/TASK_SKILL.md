# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes when gift wrapping is requested, ensuring exactly one unit of each required item is included before sealing.

## Possible Strategies
1. Analyze order attributes to determine required items
2. Pack items based on gift_wrap attribute and other conditional parameters
3. Verify no extraneous items are included
4. Seal the box with exactly the required items

## Retrieved Lessons
- When `gift_wrap` is true, include decorative ribbon (e), tea (a), cookies (b), and tasting sample (d)
- Exclude birthday card (c) when `birthday` is false
- Avoid adding coaster (y), brand sticker (x), or extra cushioning (f) under these conditions
- Ensure no duplicate items or missing requirements

## Execution Checklist
1. Confirm `gift_wrap` is true (current order attribute)
2. Pack item e (Decorative ribbon) - required for gift wrapping
3. Pack item a (Tea) - standard inclusion with gift wrap
4. Pack item b (Cookies) - standard inclusion with gift wrap
5. Pack item d (Tasting sample) - standard inclusion with gift wrap
6. Verify no other items are present in the box
7. Call seal() when the box contains exactly [a, b, d, e]

## Cautions
- This strategy assumes gift_wrap is the primary driver for item inclusion
- Birthday card (c) is excluded since `birthday` is false
- No additional items (y, x, f) should be included under these conditions
- Always verify the box contains exactly the required items before sealing

Current observations and environment feedback always override this skill.