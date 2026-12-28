# Gift Box Packing for Courier and Member Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for courier delivery and member status orders based on fixed store policy.

## Possible Strategies
1. Check order attributes (courier, member) against store policy
2. Identify required items based on profile-specific rules
3. Pack each required item exactly once
4. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **gift-box-packing-policy**: Attribute-based item selection
- **multi-select-gb09-r11**: Courier/member profile requirements
- **multi-select-gb09-r12**: Profile-specific item rules

## Execution Checklist
1. Check courier delivery status (true)
2. Check member status (true)
3. Identify required items:
   - d (Tasting sample): Required if gift_wrap is false (true)
   - f (Extra cushioning pad): Required if courier is true (true)
   - x (Brand sticker): Required if member is true (true)
4. Pack items d, f, x exactly once
5. Seal the box only when it contains exactly these three items and no others

## Cautions
- Policy may vary between profiles; always verify against current order attributes
- Items are only packed if their required condition is met
- No item can be removed once packed
- Sealing is restricted to the exact packing state
- Extra items or multiple copies of required items result in failed sealing

Current observations and environment feedback always override this skill.