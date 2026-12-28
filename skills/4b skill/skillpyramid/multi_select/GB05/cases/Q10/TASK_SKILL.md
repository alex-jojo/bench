# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order based on order attributes (birthday, courier, member) and seal the box.

## Possible Strategies
1. Evaluate order attributes: birthday (true), courier (true), member (true).
2. Apply attribute-specific rules from retrieved skills to determine required items.
3. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **Attribute-Driven Packing**: Use "gift-packing-based-on-order-attributes" to map attributes to items.
- **Profile-Specific Rules**: Apply "multi-select-gb05-r05" for attribute-to-item mapping.
- **Profile-Specific Constraints**: Follow "multi-select-gb05-r15" for profile-specific rules.

## Execution Checklist
- **Check birthday**: True → pack "c" (Birthday card).
- **Check courier**: True → pack "d" (Tasting sample) and "f" (Extra cushioning pad).
- **Check member**: True → pack "x" (Brand sticker).
- **Avoid extra items**: Do not pack "a" (Tea), "b" (Cookies), "e" (Decorative ribbon), "y" (Coaster) as they are not required.
- **Seal the box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Ensure no extra items are packed. Verify that all required items are included.
- Avoid assuming gift wrapping is needed if "gift_wrap" is false.
- Current observations and environment feedback always override this skill.