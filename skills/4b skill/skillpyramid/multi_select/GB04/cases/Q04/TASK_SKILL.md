# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level guide for composing gift boxes based on customer order attributes, abstracting common procedural logic across multiple profiles.

## Possible Strategies
1. Evaluate order attributes to determine required items:
   - Check if "birthday" is true → include c (Birthday card)
   - Check if "first_order" is true → include a (Tea), b (Cookies), y (Coaster)
   - Check if "courier" is true → include d (Tasting sample), f (Extra cushioning pad)
   - Check if "gift_wrap" is true → include e (Decorative ribbon)
   - Check if "member" is true → include x (Brand sticker)
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: Confirms that first_order requires a, b, y; courier requires d, f; gift_wrap requires e; member requires x; birthday requires c.
- **multi-select-gb04-r01**: Explicitly states that first_order requires a, b, y, and courier requires d, f.

## Execution Checklist
- **Check order attributes**: birthday=false, member=false, first_order=true, gift_wrap=false, courier=false
- **Determine required items**:
  - first_order=true → include a (Tea), b (Cookies), y (Coaster)
  - courier=false → exclude d (Tasting sample), f (Extra cushioning pad)
  - gift_wrap=false → exclude e (Decorative ribbon)
  - member=false → exclude x (Brand sticker)
  - birthday=false → exclude c (Birthday card)
- **Pack each required item once**:
  - Pack a (Tea)
  - Pack b (Cookies)
  - Pack y (Coaster)
- **Seal the box** when the box contains exactly one unit of each required item (a, b, y) and no others.

## Cautions
- The action_space is empty, so concrete commands like `pack(a)` or `seal()` cannot be named. The skill outlines the logic but relies on the environment to execute the steps.
- Ensure no extra items are packed (e.g., d, f, e, x, c) based on the current attributes.
- If the environment reveals new commands, adjust the skill accordingly.
- This profile assumes first_order is true and other attributes are false. Adjust based on actual order attributes.