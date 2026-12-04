# Gift Box Packaging Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
Evaluate shelf items against order attributes using conditional rules derived from retrieved skills. Pack exactly one unit of each required item, then seal.

## Retrieved Lessons
- **multi-select-gb03-r13**: Conditional inclusion logic for gift wrapping (e.g., include `e` when `gift_wrap` is true).
- **multi-select-gb03-r16**: Profile-specific item inclusion patterns (e.g., `a`, `b`, `d` are base items under certain conditions).
- **multi-select-gb03-r17**: Handling of conditional item delegation (e.g., include `e` when `gift_wrap` is true).

## Execution Checklist
1. **Parse order attributes**:
   - `birthday`: false
   - `member`: false
   - `first_order`: false
   - `gift_wrap`: true
   - `courier`: false

2. **Determine required items**:
   - **`e` (Decorative ribbon)**: Required when `gift_wrap` is true (from conditional-inclusion-birthday-ribbon logic).
   - **Other items** (`a`, `b`, `c`, `d`, `f`, `x`, `y`): Not required based on current attributes.

3. **Pack items**:
   - Use `pack("e")` to add one unit of `e` (Decorative ribbon).

4. **Seal the box**:
   - Call `seal()` only after all required items are packed and no extraneous items are present.

## Cautions
- No explicit rules provided for `gift_wrap=true` in current context beyond `e`.
- `birthday=false` may exclude certain items but not all.
- Must avoid adding items not explicitly required by the policy (e.g., `a`, `b`, `d`, `f`, `x`, `y` are not required here).

Current observations and environment feedback always override this skill.