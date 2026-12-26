# Gift Packing Based on Profile Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer profile attributes (birthday, member, first_order, gift_wrap, courier) and seal the box.

## Possible Strategies
1. **Always required items**: Pack `a` (Tea) and `b` (Cookies) regardless of other attributes.
2. **Conditional requirements**:
   - `c` (Birthday card) if `birthday` is true.
   - `d` (Tasting sample) if `courier` is true.
   - `e` (Decorative ribbon) and `f` (Extra cushioning pad) if `gift_wrap` is true.
   - `x` (Brand sticker) if `member` is true.
   - `y` (Coaster) if `first_order` is true.
3. **Seal the box** only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Attribute Mapping**: `a` and `b` are always required. `c` depends on `birthday`, `d` on `courier`, `e` and `f` on `gift_wrap`, `x` on `member`, and `y` on `first_order`.
- **Policy Enforcement**: Items are required by at most two attributes. Always pack `a` and `b`. Avoid packing items not explicitly required by attribute conditions.

## Execution Checklist
1. **Check attributes**:
   - `birthday`: true → pack `c`.
   - `courier`: true → pack `d`.
   - `gift_wrap`: true → pack `e` and `f`.
   - `member`: true → pack `x`.
   - `first_order`: true → pack `y`.
2. **Pack items**:
   - `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y` (each once).
3. **Seal** the box after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- **Over-packaging**: Strictly follow the "at most two attributes" rule. Avoid adding items not explicitly required by attribute conditions.
- **Unresolved Uncertainties**: `x` (Brand sticker) and `y` (Coaster) may depend on additional attributes not tested here. Confirm their inclusion based on current profile.
- **Sealing**: Only seal when the box contains exactly one unit of each required item. Extra items or missing items result in a failed task.

Current observations and environment feedback always override this skill.