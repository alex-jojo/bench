# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with birthday-specific requirements using conditional item inclusion rules based on order attributes.

## Possible Strategies
Evaluate each shelf item against the current order's attributes (birthday, courier, member, etc.) using predefined conditional rules. Pack exactly one unit of each item determined to be required, then seal the box.

## Retrieved Lessons
- **multi-select-gb06-r19**: Conditional item inclusion based on order attributes (e.g., `c` for `birthday`, `f` for `courier`)
- **multi-select-gb06-r16**: Profile-specific requirements for `birthday`, `courier`, and `member` status
- **multi-select-gb06-r15**: Enforce exact unit counts (one per required item)
- **multi-select-gb06-r12**: Attribute-based selection (e.g., `e` if `gift_wrap` is true)
- **multi-select-gb06-r08**: Policy enforcement for required items and sealing

## Execution Checklist
1. **Evaluate Conditional Inclusion**:
   - Include `c` (Birthday card) if `birthday` is true
   - Include `f` (Extra cushioning pad) if `courier` is true
   - Exclude items not explicitly required by rules (e.g., `d`, `x`, `y`)

2. **Pack Required Items**:
   - Use `pack(item)` for each required item identified in step 1
   - Ensure exactly one unit of each required item is present

3. **Seal the Box**:
   - Confirm no unneeded items are included
   - Call `seal()` only when all required items are packed

## Cautions
- Avoid packing unneeded items (e.g., `d`, `x`, `y`) unless explicitly required by rules
- Ensure exactly one unit of each required item is present
- Verify attribute conditions before including items (e.g., `c` only if `birthday` is true)
- Do not assume additional rules for `member` status unless explicitly defined

Current observations and environment feedback always override this skill.