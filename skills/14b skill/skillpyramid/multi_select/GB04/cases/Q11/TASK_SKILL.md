# Gift Box Packing Policy Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to store policy by evaluating item requirements against order attributes (courier, gift_wrap, member, birthday, first_order), ensuring exactly one unit of each required item is packed, and sealing the box when complete.

## Possible Strategies
1. Evaluate item requirements based on order attributes using conditional rules derived from historical profiles.
2. Pack each required item exactly once using the `pack(item)` tool.
3. Seal the box using `seal()` only when all required items are included and no extraneous items are present.

## Retrieved Lessons
- **multi-select-gb04-r08** (birthday card inclusion logic): Includes `e` (Decorative ribbon) if `gift_wrap` is true, and includes `c` (Birthday card) if `birthday` is true.
- **multi-select-gb04-r11** (attribute-based item selection): Packs `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `first_order` is true.
- **multi-select-gb04-r15** (profile-specific packing rules): Packs `b` (Cookies) if `member` is true, `e` (Decorative ribbon) if `gift_wrap` is true, and `f` (Extra cushioning pad) if `courier` is true.

## Execution Checklist
1. **Check order attributes**:
   - `gift_wrap` is true → include `e` (Decorative ribbon).
   - `member` is true → include `b` (Cookies).
   - `courier` is true → include `f` (Extra cushioning pad).
   - `first_order` is false → do not include `a` (Tea) or `d` (Tasting sample).
   - `birthday` is false → do not include `c` (Birthday card).
2. **Pack required items**:
   - Use `pack("b")` for Cookies.
   - Use `pack("e")` for Decorative ribbon.
   - Use `pack("f")` for Extra cushioning pad.
3. **Verify no extraneous items**:
   - Exclude `a`, `c`, `d`, `x`, `y` as they are not required by current attributes.
4. **Seal the box**:
   - Use `seal()` only when exactly one unit of each required item is present (`b`, `e`, `f`).

## Cautions
- Avoid adding items not explicitly required by current attributes (e.g., `a`, `c`, `d`, `x`, `y`).
- Ensure no more than one unit of any required item is packed.
- Confirm all required items are included before sealing.
- If `first_order` is true or `birthday` is true in future episodes, adjust item inclusion accordingly.

Current observations and environment feedback always override this skill.