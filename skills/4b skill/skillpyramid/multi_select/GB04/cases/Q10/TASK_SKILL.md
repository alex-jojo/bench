# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Compose a gift box with exactly one unit of each required item based on customer order attributes (birthday, member, courier).

## Possible Strategies
1. Identify required items using attribute-driven rules:
   - `birthday` → include c (Birthday card)
   - `courier` → include d (Tasting sample), f (Extra cushioning pad)
   - `member` → include x (Brand sticker)
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **multi-select-gb04-r01**: Birthday, courier, and member attributes determine inclusion of c, d/f, and x respectively
- **attribute-driven-gift-box-packing-pattern**: Items are required based on up to two attributes
- **gift-box-packing-attribute-pattern**: Items are included based on specific attribute combinations

## Execution Checklist
1. Check order attributes:
   - birthday: true → include c
   - courier: true → include d, f
   - member: true → include x
2. Pack items in any order:
   - pack('c')
   - pack('d')
   - pack('f')
   - pack('x')
3. Seal the box only when it contains exactly one unit of each required item (c, d, f, x) and no others

## Cautions
- Only include items explicitly required by the attributes
- Do not add extra items (e.g., e (Decorative ribbon) is not required here)
- Verify that the box contains exactly one unit of each required item before sealing
- Current observations and environment feedback always override this skill