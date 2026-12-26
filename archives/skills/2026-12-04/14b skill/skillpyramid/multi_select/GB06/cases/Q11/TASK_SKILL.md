# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with conditional item inclusion rules based on order attributes (courier, gift_wrap, member, etc.)

## Possible Strategies
Evaluate order attributes against predefined conditional rules to determine required items. Pack exactly one unit of each required item and seal the box when complete.

## Retrieved Lessons
- **multi-select-gb06-r08** provides atomic rules for item inclusion: 
  - `e` (Decorative ribbon) if `gift_wrap` is true
  - `f` (Extra cushioning pad) if `courier` is true
  - Excludes items like `d`, `x`, and `y` unless explicitly validated
- **multi-select-gb06-r15** emphasizes packing exactly one unit of each required item
- **multi-select-gb06-r12** confirms that `e` must be included when `gift_wrap` is true

## Execution Checklist
1. **Evaluate Order Attributes**:
   - Current attributes: `gift_wrap` = true, `courier` = true, `member` = true, `birthday` = false, `first_order` = false
2. **Apply Conditional Rules**:
   - Include `e` (Decorative ribbon) because `gift_wrap` is true
   - Include `f` (Extra cushioning pad) because `courier` is true
   - Exclude all other items (`a`, `b`, `c`, `d`, `x`, `y`) as they are not required by the rules
3. **Pack Required Items**:
   - Use `pack("e")` and `pack("f")` to add one unit each of required items
4. **Seal the Box**:
   - Call `seal()` only when exactly one unit of each required item is present and no extraneous items are included

## Cautions
- Must strictly follow conditional rules to avoid overpacking or underpacking
- Incorrect item inclusion (e.g., adding `d` or `x`) will fail task success even if sealing is attempted
- Courier and gift_wrap attributes often correlate with specific items (e.g., `f` for courier, `e` for gift wrap)
- Do not assume member status affects item inclusion unless explicitly defined in rules

Current observations and environment feedback always override this skill.