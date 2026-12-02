# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box according to the fixed packing policy.

## Possible Strategies
1. Apply conditional rules based on order attributes (birthday, gift_wrap, first_order, courier)
2. Pack one unit of each required item using `pack(item)` 
3. Seal the box with `seal()` after confirming exact item composition

## Retrieved Lessons
- **Birthday card (c)**: Required when `birthday` is true (confirmed in R12 and R13)
- **Decorative ribbon (e)**: Required when `gift_wrap` is true (confirmed in R13)
- **Extra cushioning pad (f)**: Required when `courier` is true (confirmed in R18)
- **Tea (a) and Cookies (b)**: Required when `first_order` is true (confirmed in R03 and R18)
- **Avoid** items d, x, y unless explicitly required by other attributes (no evidence of necessity)

## Execution Checklist
- **Check order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true
- **Pack required items**:
  - `pack("c")` for birthday card (birthday=true)
  - `pack("e")` for decorative ribbon (gift_wrap=true)
  - `pack("f")` for extra cushioning pad (courier=true)
  - `pack("a")` for tea (first_order=true)
  - `pack("b")` for cookies (first_order=true)
- **Verify box contents**: Ensure exactly [a, b, c, e, f] with no extras
- **Call seal()**: Final action when box contains exactly the required items

## Cautions
- Do not pack items not explicitly required by attributes (d, x, y)
- Reserve final call for `seal()` to ensure correct composition
- Attributes may interact (e.g., birthday + gift_wrap could influence item requirements)
- Historical records show inconsistent patterns for a, b, e, f - prioritize current attribute values

Current observations and environment feedback always override this skill.