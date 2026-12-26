# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (first_order, gift_wrap, courier, birthday, member)

## Possible Strategies
Evaluate each shelf item against explicit rules derived from order attributes:
1. Check if item inclusion is required by one or two attributes
2. Pack exactly one unit of each required item
3. Seal only when all required items are present and no unneeded items are added

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Framework for evaluating item inclusion based on order attributes
- **multi-select-gb11-r09**: Gift wrap (true) requires decorative ribbon (e), first_order (true) + non-member requires cookies (b), brand stickers (x) excluded when member is false
- **multi-select-gb11-r17**: Birthday (true) requires tea (a), cookies (b), birthday card (c)
- **multi-select-gb11-r19**: Gift wrap (true) requires decorative ribbon (e), first_order (true) requires tea (a), cookies (b), tasting sample (d)
- **multi-select-gb11-r07**: Courier (true) requires tea (a), cookies (b), extra cushioning (f)

## Execution Checklist
1. **Evaluate order attributes**: 
   - first_order: true
   - gift_wrap: true
   - courier: true
   - birthday: false
   - member: false

2. **Determine required items**:
   - **b (Cookies)**: Required for first_order (true) and non-member (false) [r09, r19]
   - **e (Decorative ribbon)**: Required for gift_wrap (true) [r09, r19]
   - **f (Extra cushioning pad)**: Required for courier (true) [r07]
   - **a (Tea)**: Required for courier (true) [r07] and first_order (true) [r19]
   - **d (Tasting sample)**: Required for first_order (true) [r19] but not consistently validated

3. **Avoid unneeded items**:
   - **x (Brand sticker)**: Excluded when member is false [r09]
   - **c (Birthday card)**: Excluded when birthday is false [r17]
   - **y (Coaster)**: Excluded when birthday is false [r19]
   - **d (Tasting sample)**: Excluded due to inconsistent evidence

4. **Pack items**:
   - Use `pack(item)` for required items: b, e, f, a
   - Do not pack d, c, x, y

5. **Seal box**:
   - Confirm box contains exactly: [b, e, f, a]
   - Ensure no extra copies or missing items
   - Call `seal()` when ready

## Cautions
- Do not assume item requirements based solely on item names (e.g., "birthday" does not automatically require "c")
- Avoid including items not explicitly required by the observed conditions
- Seal only when all required items are present and no unneeded items are added
- D (Tasting sample) inclusion is uncertain - exclude unless explicitly required by additional evidence
- Courier (true) may require multiple items (a, b, f) based on different trajectories

Current observations and environment feedback always override this skill.