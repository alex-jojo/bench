# Gift Box Policy Verification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box-packing-policy: Pack exactly one unit of each required item based on order attributes (birthday, member, gift_wrap) and fixed store policy.

## Possible Strategies
Evaluate each shelf item against the order's attributes (birthday: true, member: true, gift_wrap: true) using the store's fixed policy that links items to combinations of these attributes. Pack required items and seal when all requirements are satisfied.

## Retrieved Lessons
- **multi-select-gb05-r15**: Establishes that item x (Brand sticker) is excluded when gift_wrap is false, but gift_wrap is true here.
- **multi-select-gb05-r17**: Confirms items a (Tea) and b (Cookies) are required when member is true.
- **multi-select-gb05-r12**: Demonstrates that item c (Birthday card) is required when birthday is true.
- **multi-select-gb05-r01**: Shows item e (Decorative ribbon) is required when gift_wrap is true.

## Execution Checklist
1. **Verify item a (Tea)**: Required when member is true (current profile: true) → Pack.
2. **Verify item b (Cookies)**: Required when member is true (current profile: true) → Pack.
3. **Verify item c (Birthday card)**: Required when birthday is true (current profile: true) → Pack.
4. **Verify item e (Decorative ribbon)**: Required when gift_wrap is true (current profile: true) → Pack.
5. **Exclude item x (Brand sticker)**: No evidence of requirement when gift_wrap is true (contrary to r15's exclusion rule for false gift_wrap).
6. **Exclude items d, f, y**: No requirement under current attributes (courier: false, first_order: false).
7. **Seal box**: Only when exactly one unit of a, b, c, e are present and no other items.

## Cautions
- Do not assume item inclusion based solely on attribute name matches (e.g., gift_wrap does not automatically require item x).
- Follow store policy over intuitive assumptions (e.g., item e is required for gift_wrap, not item x).
- Avoid adding extra copies of any item (e.g., only one unit of each required item).
- Courier delivery (courier: false here) does not trigger additional requirements.

Current observations and environment feedback always override this skill.