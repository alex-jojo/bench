# Gift Wrap Item Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box when gift wrapping is enabled, based on order attributes and shelf inventory.

## Possible Strategies
1. **Confirm gift_wrap status**: Verify `gift_wrap: true` requires decorative and protective elements.
2. **Apply conditional rules**:
   - **Always include** `f` (Extra cushioning pad) for structural integrity.
   - **Include** `e` (Decorative ribbon) when `gift_wrap: true`.
   - **Exclude** `c` (Birthday card) when `birthday: false`.
   - **Exclude** `d` (Tasting sample) as no rule mandates it for this profile.
   - **Exclude** `a`, `b`, `x`, `y` due to missing attribute triggers.
3. **Execute pack operations** for required items `e` and `f`.
4. **Seal** only after confirming exactly these items.

## Retrieved Lessons
- **conditional-item-inclusion-policy**: Always include `f`; include `e` for `gift_wrap: true`.
- **multi-select-gb07-r10**: `e` is required for `gift_wrap: true`; `a`/`b` depend on `first_order` (false here).
- **multi-select-gb07-r06**: `e` is required for `gift_wrap: true`; `f` is required for `courier: true` (but not needed here).

## Execution Checklist
- **Check gift_wrap status**: Confirm `gift_wrap: true` (current observation).
- **Pack `e` (Decorative ribbon)**: Required for gift wrapping.
- **Pack `f` (Extra cushioning pad)**: Always required.
- **Verify no extras**: Ensure only `e` and `f` are in the box.
- **Seal**: Call `seal()` after packing exactly `e` and `f`.

## Cautions
- **Avoid assumptions**: Do not include items without explicit rules (e.g., `d` is untested).
- **No partial seals**: Only seal when the box contains exactly `e` and `f`.
- **Adapt to changes**: If attributes change (e.g., `courier: true`), adjust inclusion rules accordingly.

Current observations and environment feedback always override this skill.