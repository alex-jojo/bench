# Gift Box Packing Policy Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items based on order attributes (birthday, courier, member) using the store's fixed packing policy.

## Possible Strategies
Evaluate shelf items against order attributes using store policy rules, prioritizing courier and birthday triggers. Use evidence from historical attempts to determine required items.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Courier delivery requires extra cushioning pad (item f)
- **multi-select-gb09-r06**: Birthday (true) requires Birthday card (item c), and absence of this item caused task failure in historical attempts

## Execution Checklist
1. **Check order attributes**:
   - `birthday: true` → Include item c (Birthday card)
   - `courier: true` → Include item f (Extra cushioning pad)
2. **Exclude unneeded items**:
   - Avoid items d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster) unless explicitly required by other attributes
   - No evidence supports inclusion of a (Tea) or b (Cookies) under current attributes
3. **Pack required items**:
   - Use `pack("c")` for Birthday card
   - Use `pack("f")` for Extra cushioning pad
4. **Seal the box**:
   - Confirm box contains exactly one unit of c and f
   - Use `seal()` to finalize

## Cautions
- Do not assume item requirements based solely on names; verify through attribute logic
- Avoid including items without explicit evidence (e.g., a, b, d, e, x, y)
- Historical failures indicate that missing required items (like c) or including unneeded items (like d) lead to task failure

Current observations and environment feedback always override this skill.