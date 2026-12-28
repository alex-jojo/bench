# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met.

## Possible Strategies
- Identify required items based on order attributes (first_order, courier, birthday)
- Pack exactly one unit of each required item
- Seal the box only when it contains exactly the required items

## Retrieved Lessons
- **attribute-driven-packing**: Packs items based on order attributes when their conditions are met
- **multi-select-gb06-r04**: Requires `c` (birthday), `x` (courier), and `e` (gift_wrap) when applicable
- **multi-select-gb06-r05**: Requires `a` (first_order), `b` (first_order), and `d` (first_order) when applicable

## Execution Checklist
1. **Check order attributes**: 
   - `first_order` is true → pack `a`, `b`, `d`
   - `courier` is true → pack `f`, `x`, `y`
   - `birthday` is true → pack `c`
2. **Pack each required item once**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("d")`
   - Call `pack("f")`
   - Call `pack("x")`
   - Call `pack("y")`
3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of each required item and no others

## Cautions
- Items are only packed when their respective conditions are met
- No items are removed once packed
- Packing order is unrestricted
- Sealing is only allowed when the box contains exactly the required items
- Conflicting rules (e.g., `a`/`b` being required or not) must be resolved by environment feedback
- Always verify the final box contains exactly the required items