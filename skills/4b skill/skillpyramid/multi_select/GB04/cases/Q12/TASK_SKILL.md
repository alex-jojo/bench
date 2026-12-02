# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift box packing for orders with defined attributes (birthday, first_order, member, gift_wrap, courier) that determine item inclusion.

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
- **attribute-driven-gift-box-packing-pattern**: Confirms that first_order and courier attributes determine inclusion of a, b, y, d, f.
- **multi-select-gb04-r01**: Specifies that first_order true requires a, b, y; courier true requires d, f.
- **gift-box-packing-attribute-pattern**: Aligns with attribute-based inclusion rules for first_order and courier.

## Execution Checklist
1. **Check order attributes**:
   - birthday: false → exclude c
   - member: false → exclude x
   - gift_wrap: false → exclude e
   - first_order: true → include a, b, y
   - courier: true → include d, f
2. **Pack one unit of each required item**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("y")`
   - Call `pack("d")`
   - Call `pack("f")`
3. **Seal the box**:
   - Call `seal()` only after all required items are packed once and no extras are added.

## Cautions
- Only pack items explicitly required by the attributes (e.g., first_order and courier).
- Avoid over-packing (e.g., including e or x when not required).
- Ensure sealing occurs only when the box contains exactly one unit of each required item.
- No item can be removed after packing.
- Current observations and environment feedback always override this skill.