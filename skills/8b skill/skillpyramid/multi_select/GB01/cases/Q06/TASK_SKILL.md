# Gift Box Packing Conditional Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packing based on order attributes, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Use conditional rules from retrieved skills to identify required items based on `gift_wrap`, `member`, and other attributes.
2. Prioritize items governed by explicit attribute checks (e.g., `gift_wrap` requiring decorative ribbon).
3. Include items from historical profiles with matching attributes (e.g., `member=true` and `gift_wrap=true`).

## Retrieved Lessons
- **conditional-item-inclusion**: Items `c` (Birthday card), `e` (Decorative ribbon), and `f` (Extra cushioning pad) are included when `birthday`, `gift_wrap`, or `courier` attributes are true, respectively.
- **multi-select-gb01-r06**: Items `a` (Tea) and `b` (Cookies) are always required, regardless of other attributes.
- **multi-select-gb01-r02**: Item `b` (Cookies) is required if `gift_wrap` is false, but this does not apply here since `gift_wrap` is true.

## Execution Checklist
1. **Check `gift_wrap` status**: Since `gift_wrap=true`, pack `e` (Decorative ribbon).
2. **Check `member` status**: Since `member=true`, include `a` (Tea) and `b` (Cookies) as per historical profiles.
3. **Avoid extraneous items**: Do not include `c`, `f`, `x`, or `y` unless explicitly required by other rules.
4. **Seal the box**: Confirm the box contains exactly `a`, `b`, and `e` before calling `seal()`.

## Cautions
- **Attribute conflicts**: Ensure rules from different skills do not contradict (e.g., `a` and `b` may always be required despite `member=true`).
- **Unresolved uncertainty**: Items like `d` (Tasting sample) and `x` (Brand sticker) lack clear inclusion rules and should be excluded unless required by other attributes.
- **Profile alignment**: Verify that historical profiles (e.g., `member=true`, `gift_wrap=true`) match the current order attributes before applying their rules.

Current observations and environment feedback always override this skill.