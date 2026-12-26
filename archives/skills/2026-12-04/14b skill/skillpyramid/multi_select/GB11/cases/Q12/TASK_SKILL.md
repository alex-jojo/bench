# Gift Box Attribute-Based Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to the store's fixed policy, which requires items based on up to two order attributes (birthday, first_order, gift_wrap, courier, member).

## Possible Strategies
1. Evaluate each shelf item against the current order attributes to determine inclusion.
2. Prioritize items required by the most relevant attributes (e.g., birthday triggers c, first_order triggers a/b/d, gift_wrap triggers e, courier triggers f).
3. Avoid including items not explicitly required by the policy or historical records.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: Suggests including a, b, d for non-birthday orders with first_order, member, or courier attributes. However, this profile has birthday=true, so c is required instead of excluding it.
- **multi-select-gb11-r01**: Confirms a, b, d, and f are required for first_order=true and courier=true. Excludes x (brand sticker) even with member=true.
- **multi-select-gb11-r04**: Shows c (birthday card) is excluded when birthday=false but should be included here since birthday=true.
- **multi-select-gb11-r08**: Indicates e (decorative ribbon) is required when gift_wrap=true, which matches this profile.

## Execution Checklist
1. **Check order attributes**: birthday=true, first_order=true, gift_wrap=true, courier=true.
2. **Pack required items**:
   - `a` (Tea) for first_order=true.
   - `b` (Cookies) for first_order=true.
   - `c` (Birthday card) for birthday=true.
   - `d` (Tasting sample) for first_order=true.
   - `e` (Decorative ribbon) for gift_wrap=true.
   - `f` (Extra cushioning pad) for courier=true.
3. **Avoid unneeded items**: x (brand sticker), y (coaster), and others not tied to current attributes.
4. **Seal the box** after adding exactly one unit of each required item.

## Cautions
- Strictly follow the policy: items may be required by at most two attributes. Do not assume additional requirements not supported by historical records.
- Verify that no unneeded items (like x or y) are included, even if they might be required under other conditions.
- Confirm that all required items are packed exactly once before sealing.

Current observations and environment feedback always override this skill.