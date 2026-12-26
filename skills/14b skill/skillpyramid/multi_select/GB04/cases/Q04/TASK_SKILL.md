# Gift Box Packing Policy for First-Order Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and pack exactly one unit of each required item for gift boxes when the customer's first_order attribute is true.

## Possible Strategies
Based on historical data, first_order: true requires specific items regardless of other attributes. Pack only items confirmed by reward points in successful first-order profiles.

## Retrieved Lessons
- multi-select-gb04-r10 confirms that first_order: true requires items a (Tea) and b (Cookies), as these earned 1 point in successful first-order packing.
- multi-select-gb04-r01 shows that including other items like c (Birthday card) or d (Tasting sample) when first_order: true but other attributes are false results in 0 reward points and task failure.
- multi-select-gb04-r14 indicates that birthday: true would add c (Birthday card), but this is false in the current profile.

## Execution Checklist
1. Verify that first_order: true in the current order profile.
2. Pack exactly one unit of item a (Tea) using `pack("a")`.
3. Pack exactly one unit of item b (Cookies) using `pack("b")`.
4. Ensure no other items are packed (all other items are unneeded for this profile).
5. Call `seal()` only when the box contains exactly ["a", "b"] with no duplicates or extra items.

## Cautions
- Do not include items like c (Birthday card) or e (Decorative ribbon) unless their specific conditions (birthday: true or gift_wrap: true) are also met.
- Never assume item requirements based on item names; follow the fixed packing policy validated by reward points.
- Verify that the box contains exactly two items (a and b) before sealing.

Current observations and environment feedback always override this skill.